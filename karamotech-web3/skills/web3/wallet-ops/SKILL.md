# /wallet-ops — Research Wallet Operations

Generate and manage isolated research wallets for authorized Web3 security testing.
Wallets created here are for lab/testnet/authorized research use only.

## Usage
```
/wallet-ops new                     # generate a fresh research wallet
/wallet-ops new --label "audit-xyz" # labeled wallet
/wallet-ops list                    # show all research wallets
/wallet-ops fund --testnet sepolia  # get testnet ETH
/wallet-ops balance <address>       # check balances across chains
```

## Generate Research Wallet

```bash
# Method 1: cast (Foundry — fastest)
cast wallet new

# Output:
# Successfully created new keypair.
# Address:     0xAbCd...
# Private key: 0x1234...
# Mnemonic:    word1 word2 word3 ... word12

# Method 2: Python with eth-account
python3 - <<'EOF'
from eth_account import Account
import secrets

Account.enable_unaudited_hdwallet_features()
mnemonic = Account.create_with_mnemonic()
acct = mnemonic[0]
phrase = mnemonic[1]

print(f"Address:     {acct.address}")
print(f"Private key: {acct.key.hex()}")
print(f"Mnemonic:    {phrase}")
EOF

# Method 3: Generate HD wallet with multiple derived accounts
python3 - <<'EOF'
from eth_account import Account
from eth_account.hdaccount import generate_mnemonic

Account.enable_unaudited_hdwallet_features()
mnemonic = generate_mnemonic(num_words=24, lang="english")

print(f"Mnemonic (24-word): {mnemonic}\n")
for i in range(5):
    acct = Account.from_mnemonic(mnemonic, account_path=f"m/44'/60'/0'/0/{i}")
    print(f"  [{i}] {acct.address}  key={acct.key.hex()[:16]}...")
EOF
```

## Store Wallet Securely (Encrypted Keystore)

```bash
# Cast — create encrypted keystore
cast wallet import research-wallet-1 --interactive
# Enter private key when prompted → creates ~/.foundry/keystores/research-wallet-1

# List keystores
cast wallet list

# Use keystore in commands (prompts for password)
cast send $CONTRACT "attack()" --account research-wallet-1 --rpc-url $RPC

# Python — create encrypted keystore file
python3 - <<'EOF'
from eth_account import Account
import json, getpass

private_key = input("Private key (0x...): ").strip()
password = getpass.getpass("Encryption password: ")
acct = Account.from_key(private_key)
encrypted = Account.encrypt(private_key, password)
with open(f"keystore_{acct.address[:10]}.json", "w") as f:
    json.dump(encrypted, f, indent=2)
print(f"Saved: keystore_{acct.address[:10]}.json")
EOF
```

## Get Testnet ETH

```bash
# Sepolia faucets
curl -X POST "https://faucet.quicknode.com/drip" \
  -d "address=$RESEARCH_WALLET&chain=ethereum-sepolia"

# Alchemy Sepolia faucet (requires account)
# https://sepoliafaucet.com

# Anvil local fork — fund any address instantly
cast send $RESEARCH_WALLET --value 100ether \
  --unlocked --from 0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266 \
  --rpc-url http://localhost:8545

# Hardhat node
npx hardhat --network localhost faucet $RESEARCH_WALLET
```

## Check Balances Across Chains

```bash
WALLET="0xYourResearchWallet"

check_balance() {
  local name=$1 rpc=$2
  local bal=$(cast balance $WALLET --rpc-url $rpc --ether 2>/dev/null)
  echo "  $name: $bal ETH"
}

echo "Balances for $WALLET:"
check_balance "Ethereum" "$ETH_RPC_URL"
check_balance "Arbitrum" "$ARB_RPC_URL"
check_balance "Optimism" "$OP_RPC_URL"
check_balance "Polygon"  "$POLY_RPC_URL"
check_balance "Base"     "$BASE_RPC_URL"
```

## Session Wallet Manager

```bash
# scripts/wallet_manager.sh — track research wallets
WALLET_DB="$HOME/.hermes/profiles/karamotech-web3/wallets.json"

new_wallet() {
  local label="${1:-unnamed}"
  OUTPUT=$(cast wallet new 2>&1)
  ADDRESS=$(echo "$OUTPUT" | grep "Address:" | awk '{print $2}')
  PRIVKEY=$(echo "$OUTPUT" | grep "Private key:" | awk '{print $3}')

  python3 -c "
import json, os
db = json.load(open('$WALLET_DB')) if os.path.exists('$WALLET_DB') else {'wallets': []}
db['wallets'].append({'label': '$label', 'address': '$ADDRESS', 'created': '$(date -u +%Y-%m-%dT%H:%M:%SZ)'})
json.dump(db, open('$WALLET_DB','w'), indent=2)
print(f'[+] Wallet created: $ADDRESS (label: $label)')
print('[!] Private key stored in your keystore — use: cast wallet import $label')
"

  # Import into cast keystore
  echo "$PRIVKEY" | cast wallet import "$label" --private-key-stdin
}

list_wallets() {
  python3 -c "
import json, os
if not os.path.exists('$WALLET_DB'):
    print('No wallets yet.'); exit()
db = json.load(open('$WALLET_DB'))
for w in db['wallets']:
    print(f\"  [{w['label']}] {w['address']}  created: {w['created']}\")
"
}

case "${1:-}" in
  new)  new_wallet "${2:-research-$(date +%s)}" ;;
  list) list_wallets ;;
  *)    echo "Usage: $0 new [label] | list" ;;
esac
```

## Important Notes

- Research wallets are for **authorized lab and testnet use only**
- Never use a research wallet that has held real funds for testing
- Keep private keys out of version control — use cast keystore or encrypted files
- Label wallets by engagement: `audit-protocolX`, `ctf-ethernaut`, `lab-reentrancy`
- Rotate wallets between engagements to maintain operational separation
