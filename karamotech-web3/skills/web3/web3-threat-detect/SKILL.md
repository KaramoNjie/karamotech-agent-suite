# /web3-threat-detect — Real-Time Web3 Threat Detection

Set up and run real-time monitoring for DeFi protocol threats.

## Usage
```
/web3-threat-detect --protocol <address> --chain mainnet
/web3-threat-detect --mempool --threshold 100000
/web3-threat-detect --wallet <address> --alert-approvals
```

## Mempool Monitoring

```python
# scripts/mempool_monitor.py
from web3 import Web3
import json, time

w3 = Web3(Web3.WebsocketProvider('wss://eth-mainnet.g.alchemy.com/v2/$ALCHEMY_API_KEY'))

FLASH_LOAN_PROVIDERS = {
    '0x7d2768de32b0b80b7a3454c06bdac94a69ddc7a9': 'Aave V2',
    '0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2': 'Aave V3',
    '0x1111111254eeb25477b68fb85ed929f73a960582': '1inch',
}

SUSPICIOUS_SIGS = {
    '0xa9059cbb': 'transfer',
    '0x095ea7b3': 'approve',
    '0xa22cb465': 'setApprovalForAll',
    '0x2e1a7d4d': 'withdraw',
    '0x51cff8d9': 'withdrawTo',
}

def check_tx(tx):
    alerts = []

    # Flash loan detection
    if tx.get('to') and tx['to'].lower() in FLASH_LOAN_PROVIDERS:
        alerts.append(f"[FLASH LOAN] {FLASH_LOAN_PROVIDERS[tx['to'].lower()]} | value={tx['value']/1e18:.2f} ETH")

    # Large approval
    if tx.get('input', '')[:10] == '0x095ea7b3':
        amount = int(tx['input'][74:], 16)
        if amount > 10**24:  # > 1M tokens
            alerts.append(f"[LARGE APPROVE] spender={tx['input'][34:74]} unlimited approval")

    # setApprovalForAll (NFT drain)
    if tx.get('input', '')[:10] == '0xa22cb465':
        alerts.append(f"[SET_APPROVAL_FOR_ALL] from={tx['from']} to contract={tx['to']}")

    return alerts

# Subscribe to pending transactions
def handle_pending(tx_hash):
    try:
        tx = w3.eth.get_transaction(tx_hash)
        alerts = check_tx(tx)
        for a in alerts:
            print(f"⚠️  {a} | tx={tx_hash.hex()}")
    except Exception:
        pass

subscription = w3.eth.subscribe('pendingTransactions')
for tx_hash in subscription:
    handle_pending(tx_hash)
```

## Protocol-Level Monitoring (OpenZeppelin Defender)

```javascript
// Sentinel config for Defender
const sentinel = {
  type: 'BLOCK',
  network: 'mainnet',
  addresses: [PROTOCOL_ADDRESS],
  abi: PROTOCOL_ABI,
  eventConditions: [
    { eventSignature: 'Paused(address)' },
    { eventSignature: 'Upgraded(address)' },
    { eventSignature: 'RoleGranted(bytes32,address,address)' },
  ],
  functionConditions: [
    {
      functionSignature: 'withdraw(uint256)',
      conditions: [{ property: 'amount', comparison: 'gte', value: '1000000000000000000000' }]
    }
  ],
  notificationChannels: ['discord-webhook', 'pagerduty']
};
```

## Liquidity Change Detector

```bash
# Poll Uniswap V3 pool reserves every block
cast call $POOL_ADDRESS "slot0()(uint160,int24,uint16,uint16,uint16,uint8,bool)" \
  --rpc-url $RPC --block latest

# Alert script
while true; do
  RESERVE=$(cast call $POOL "getReserves()(uint112,uint112,uint32)" --rpc-url $RPC)
  R0=$(echo $RESERVE | cut -d' ' -f1)
  echo "$(date +%s) $R0" >> reserve_log.txt

  # Check 10% drop in last 5 readings
  python3 -c "
data=open('reserve_log.txt').readlines()[-5:]
if len(data)==5:
    vals=[int(l.split()[1]) for l in data]
    change=(vals[-1]-vals[0])/vals[0]*100
    if change < -10:
        print(f'ALERT: Reserve dropped {change:.1f}% in last 5 blocks')
"
  sleep 12  # ~1 block
done
```

## Governance Attack Detector

```python
# Watch for flash loan + governance vote in same block
from web3 import Web3

def detect_gov_attack(block_number):
    block = w3.eth.get_block(block_number, full_transactions=True)
    flash_loans = []
    gov_votes = []

    for tx in block['transactions']:
        if tx['to'] in FLASH_LOAN_PROVIDERS:
            flash_loans.append(tx['hash'])
        if tx['to'] == GOVERNANCE_CONTRACT:
            sig = tx['input'][:10]
            if sig in ('0x56781388', '0x15373e3d'):  # castVote / castVoteWithReason
                gov_votes.append(tx['hash'])

    if flash_loans and gov_votes:
        print(f"⚠️  GOVERNANCE ATTACK DETECTED in block {block_number}")
        print(f"   Flash loans: {[h.hex() for h in flash_loans]}")
        print(f"   Governance votes: {[h.hex() for h in gov_votes]}")
```

## Response Playbook

### Detected: Suspicious Large Approval
1. Identify spender address — check if contract, check Etherscan labels
2. Cross-reference with known drainer patterns
3. Alert users via official channels immediately
4. If protocol has Guardian role: call `pause()`
5. Post warning in Discord/Telegram with Revoke.cash link

### Detected: Flash Loan in Same Block as Admin Call
1. Immediately check if any protocol state changed
2. Check for unauthorized minting, ownership transfer, or fee changes
3. If confirmed attack: `pause()` and announce
4. Preserve all transaction hashes and block numbers for post-mortem

### Detected: Mempool Frontrunning Victim TX
1. Document sandwich bundle (frontrun + victim + backrun TXs)
2. Estimate victim loss
3. Report to Flashbots / MEV-Share for potential refund mechanism
4. File with Forta Network for MEV bot tracking

## Forta Alert Webhook

```python
# Receive Forta alerts
from flask import Flask, request
app = Flask(__name__)

@app.post('/forta-webhook')
def forta():
    data = request.json
    for alert in data.get('alerts', []):
        severity = alert['severity']
        desc = alert['description']
        if severity in ('CRITICAL', 'HIGH'):
            send_discord_alert(f"🚨 [{severity}] {desc}")
    return 'ok'
```
