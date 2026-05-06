#!/bin/bash
# Run comprehensive Slither audit on a contract or directory

set -euo pipefail

TARGET="${1:-}"
APIKEY="${ETHERSCAN_API_KEY:-}"
OUT_DIR="./slither-results"

usage() {
  echo "Usage: $0 <contract_address|./path/to/contracts> [chain]"
  echo "  chain: mainnet (default), polygon, arbitrum, optimism, bsc"
  exit 1
}

[[ -z "$TARGET" ]] && usage

CHAIN="${2:-mainnet}"
mkdir -p "$OUT_DIR"

if [[ "$TARGET" =~ ^0x[0-9a-fA-F]{40}$ ]]; then
  echo "[*] Fetching source from Etherscan: $TARGET ($CHAIN)"
  slither "$TARGET" \
    --etherscan-apikey "$APIKEY" \
    --detect all \
    --print human-summary,contract-summary \
    --json "$OUT_DIR/report.json" \
    2>&1 | tee "$OUT_DIR/slither.log"
else
  echo "[*] Analyzing local contracts: $TARGET"
  slither "$TARGET" \
    --detect all \
    --print human-summary,contract-summary,call-graph,inheritance-graph \
    --json "$OUT_DIR/report.json" \
    2>&1 | tee "$OUT_DIR/slither.log"
fi

echo ""
echo "==== CRITICAL & HIGH findings ===="
python3 - "$OUT_DIR/report.json" <<'EOF'
import json, sys

with open(sys.argv[1]) as f:
    data = json.load(f)

findings = data.get("results", {}).get("detectors", [])
critical = [d for d in findings if d["impact"] in ("High", "Critical")]

if not critical:
    print("No critical/high findings.")
    sys.exit(0)

for d in sorted(critical, key=lambda x: x["impact"]):
    print(f"[{d['impact'].upper()}] {d['check']}")
    print(f"  {d['description'][:200]}")
    for e in d.get("elements", []):
        src = e.get("source_mapping", {})
        print(f"  File: {src.get('filename_short','?')} line {src.get('lines',['?'])[0]}")
    print()
EOF

echo "[+] Full report: $OUT_DIR/report.json"
echo "[+] Log: $OUT_DIR/slither.log"
