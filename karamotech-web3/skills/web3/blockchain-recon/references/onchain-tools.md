# On-Chain Investigation Tools

## Etherscan / Block Explorers

| Chain | Explorer |
|-------|----------|
| Ethereum | etherscan.io |
| Polygon | polygonscan.com |
| Arbitrum | arbiscan.io |
| Optimism | optimistic.etherscan.io |
| BSC | bscscan.com |
| Base | basescan.org |
| Avalanche | snowtrace.io |
| Fantom | ftmscan.com |

**Key Etherscan API calls:**
```bash
# Token holders
curl "https://api.etherscan.io/api?module=token&action=tokenholderlist&contractaddress=$TOKEN&apikey=$KEY"

# Contract source code
curl "https://api.etherscan.io/api?module=contract&action=getsourcecode&address=$CONTRACT&apikey=$KEY"

# Internal transactions
curl "https://api.etherscan.io/api?module=account&action=txlistinternal&address=$ADDRESS&apikey=$KEY"
```

## Tenderly

```bash
# Simulate a transaction
curl -X POST "https://api.tenderly.co/api/v1/account/$ACCOUNT/project/$PROJECT/simulate" \
  -H "X-Access-Key: $TENDERLY_ACCESS_KEY" \
  -d '{
    "network_id": "1",
    "from": "0xAttacker",
    "to": "0xTarget",
    "input": "0xcalldata",
    "gas": 8000000,
    "save": true
  }'
```

## Phalcon (BlockSec)
- Transaction explorer with call trace visualization
- URL: `https://phalcon.blocksec.com/explorer/tx/eth/$TX_HASH`
- Best for: flash loan attack analysis, cross-protocol call traces

## Dune Analytics SQL

```sql
-- Find large approvals to an address
SELECT block_time, tx_hash, "from", value
FROM erc20_ethereum.evt_Approval
WHERE spender = 0xSuspiciousAddress
  AND block_time > NOW() - INTERVAL '7 days'
ORDER BY value DESC
LIMIT 100;

-- Track protocol TVL change
SELECT date_trunc('day', block_time) as day,
       SUM(value)/1e18 as net_flow
FROM erc20_ethereum.evt_Transfer
WHERE contract_address = 0xToken
  AND ("to" = 0xProtocol OR "from" = 0xProtocol)
GROUP BY 1
ORDER BY 1 DESC;
```

## Arkham Intelligence
- Entity labeling (maps addresses to known entities)
- Fund flow visualization
- Portfolio tracking for attacker wallets

## Nansen
- Wallet profiling: smart money, DEX traders, NFT whales
- Token god mode: holder analysis, transfer history
- Alert on address activity

## cast Quick Reference

```bash
# Decode any TX calldata
cast decode-calldata "functionName(type1,type2)" $CALLDATA

# Get block info
cast block latest --rpc-url $RPC

# Trace a TX
cast run $TX_HASH --rpc-url $RPC -vvvv

# Calculate function selector
cast sig "transfer(address,uint256)"

# Find slot for a mapping key
cast index address $KEY 0  # slot 0, key type address

# Check contract code
cast code $ADDRESS --rpc-url $RPC

# ENS lookup
cast resolve-name vitalik.eth --rpc-url $RPC

# Get logs
cast logs --address $CONTRACT --rpc-url $RPC \
  --from-block 18000000 --to-block 18100000
```

## Forta Network — Threat Intelligence
- Bot library: `https://app.forta.network/alerts`
- Key bot IDs:
  - Flash loan detector: `0x9aaa5cd64000000001b59ef85df7def885b1e`
  - Reentrancy: `0xe4a8660b5d79c0c64ac6bfd3b9871b77c98eaaa9`
  - Phishing detector: `0x8badbf2ad65abc3df5533e9ba8408938a9b86571`
  - MEV bot: `0xcd9988f3d5c993592b61048628c28a7424235760`

```bash
# Query Forta API
curl "https://api.forta.network/alerts?addresses=$ADDRESS&limit=100" \
  -H "Authorization: Bearer $FORTA_API_KEY"
```
