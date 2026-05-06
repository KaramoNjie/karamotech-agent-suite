#!/usr/bin/env python3
"""
Web3 Mempool Monitor
Watches pending transactions for suspicious activity:
- Flash loan initiation
- Unlimited token approvals
- setApprovalForAll (NFT drain setup)
- Large ETH movements
"""

import os, sys, json, asyncio
from web3 import AsyncWeb3, WebSocketProvider

RPC_WS = os.getenv("ETH_WS_URL", "wss://eth-mainnet.g.alchemy.com/v2/YOUR_KEY")
THRESHOLD_ETH = float(os.getenv("ALERT_THRESHOLD_ETH", "100"))

FLASH_LOAN_PROVIDERS = {
    "0x7d2768de32b0b80b7a3454c06bdac94a69ddc7a9": "Aave V2",
    "0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2": "Aave V3",
    "0x9a8f92a830a5cb89a3816e3d267cb7791c16b04d": "dYdX",
    "0x1111111254eeb25477b68fb85ed929f73a960582": "1inch",
}

FUNC_SIGS = {
    "0x095ea7b3": "approve(address,uint256)",
    "0xa22cb465": "setApprovalForAll(address,bool)",
    "0xd505accf": "permit(address,address,uint256,uint256,uint8,bytes32,bytes32)",
    "0x2e1a7d4d": "withdraw(uint256)",
}


def analyze_tx(tx) -> list[str]:
    alerts = []
    inp = (tx.get("input") or "0x")

    # Flash loan
    to = (tx.get("to") or "").lower()
    if to in FLASH_LOAN_PROVIDERS:
        alerts.append(f"FLASH_LOAN via {FLASH_LOAN_PROVIDERS[to]}")

    sig = inp[:10]

    # Unlimited approve
    if sig == "0x095ea7b3" and len(inp) >= 138:
        amount = int(inp[74:138], 16)
        if amount >= 2**128:
            spender = "0x" + inp[34:74][-40:]
            alerts.append(f"UNLIMITED_APPROVE spender={spender}")

    # setApprovalForAll
    if sig == "0xa22cb465":
        alerts.append(f"SET_APPROVAL_FOR_ALL on {tx.get('to','?')}")

    # permit (gasless approval drain)
    if sig == "0xd505accf":
        alerts.append(f"PERMIT_CALL (EIP-2612) on {tx.get('to','?')}")

    # Large ETH
    value = tx.get("value", 0)
    if isinstance(value, int) and value > THRESHOLD_ETH * 10**18:
        alerts.append(f"LARGE_ETH_TRANSFER {value/10**18:.2f} ETH")

    return alerts


async def monitor():
    async with AsyncWeb3(WebSocketProvider(RPC_WS)) as w3:
        print(f"[*] Connected to {RPC_WS[:40]}...")
        print(f"[*] Monitoring mempool (ETH threshold: {THRESHOLD_ETH} ETH)")

        sub_id = await w3.eth.subscribe("newPendingTransactions")
        print(f"[*] Subscribed: {sub_id}")

        async for event in w3.socket.process_subscriptions():
            tx_hash = event["result"]
            try:
                tx = await w3.eth.get_transaction(tx_hash)
                alerts = analyze_tx(dict(tx))
                for alert in alerts:
                    print(f"⚠️  [{alert}] tx={tx_hash.hex()} from={tx.get('from','?')[:10]}...")
            except Exception:
                pass


if __name__ == "__main__":
    asyncio.run(monitor())
