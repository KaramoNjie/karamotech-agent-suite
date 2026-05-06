#!/bin/bash
# Sync karamotech profiles from WSL to Kali VM
# Usage: bash sync-to-kali.sh [profile]
#   profile: karamotech | karamotech-web3 | both (default: both)

set -euo pipefail

KALI="kali@192.168.101.129"
KEY="$HOME/.ssh/kali_sync"
HERMES_LOCAL="$HOME/.hermes"
TARGET="${1:-both}"

SSH="ssh -i $KEY -o StrictHostKeyChecking=no"
SCP="scp -i $KEY -o StrictHostKeyChecking=no"
RSYNC="rsync -avz -e 'ssh -i $KEY -o StrictHostKeyChecking=no'"

sync_profile() {
  local profile="$1"
  echo "[*] Syncing profile: $profile"

  # Export fresh tar from local
  cd "$HOME" && hermes profile export "$profile" > /dev/null
  echo "  ✓ Exported $profile.tar.gz"

  # Copy to Kali
  $SCP "$HOME/$profile.tar.gz" "$KALI:~/"
  echo "  ✓ Copied to Kali"

  # Delete existing profile on Kali then reimport fresh
  $SSH "$KALI" "
    export PATH=\$HOME/.local/bin:\$HOME/hermes-agent/venv/bin:\$PATH
    hermes profile delete $profile --yes 2>/dev/null || true
    hermes profile import ~/$profile.tar.gz 2>&1 | grep -E 'Import|Error|✓'
  "
  echo "  ✓ Imported on Kali"
  echo ""
}

case "$TARGET" in
  karamotech)     sync_profile karamotech ;;
  karamotech-web3) sync_profile karamotech-web3 ;;
  both)
    sync_profile karamotech
    sync_profile karamotech-web3
    ;;
  *)
    echo "Usage: $0 [karamotech|karamotech-web3|both]"
    exit 1
    ;;
esac

echo "=== Profiles on Kali ==="
$SSH "$KALI" "
  export PATH=\$HOME/.local/bin:\$HOME/hermes-agent/venv/bin:\$PATH
  hermes profile list
"
