#!/bin/bash
# Generate a new research wallet and store it securely
# Usage: bash new_wallet.sh [label]

set -euo pipefail

LABEL="${1:-research-$(date +%s)}"
WALLET_DIR="$HOME/.hermes/profiles/karamotech-web3/wallets"
WALLET_DB="$WALLET_DIR/wallets.json"

mkdir -p "$WALLET_DIR"
chmod 700 "$WALLET_DIR"

# Generate wallet
OUTPUT=$(cast wallet new 2>&1)
ADDRESS=$(echo "$OUTPUT" | grep -i "address" | awk '{print $NF}')
PRIVKEY=$(echo "$OUTPUT" | grep -i "private key" | awk '{print $NF}')

# Encrypt and store keystore
echo "$PRIVKEY" | cast wallet import "$LABEL" --private-key-stdin

# Log to wallet DB (no private keys stored here)
python3 - <<EOF
import json, os
db = json.load(open("$WALLET_DB")) if os.path.exists("$WALLET_DB") else {"wallets": []}
import datetime
db["wallets"].append({
    "label": "$LABEL",
    "address": "$ADDRESS",
    "keystore": "$LABEL",
    "created": datetime.datetime.utcnow().isoformat() + "Z"
})
json.dump(db, open("$WALLET_DB", "w"), indent=2)
EOF
chmod 600 "$WALLET_DB"

echo ""
echo "✓ Research wallet created"
echo "  Label:    $LABEL"
echo "  Address:  $ADDRESS"
echo "  Keystore: ~/.foundry/keystores/$LABEL"
echo ""
echo "Use with:  cast send \$CONTRACT 'fn()' --account $LABEL --rpc-url \$RPC"
echo "Balance:   cast balance $ADDRESS --rpc-url \$ETH_RPC_URL --ether"
