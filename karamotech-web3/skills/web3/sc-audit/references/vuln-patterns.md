# Smart Contract Vulnerability Patterns

## Reentrancy

### Single-function (SWC-107)
```solidity
// VULNERABLE
function withdraw(uint amount) external {
    require(balances[msg.sender] >= amount);
    (bool ok,) = msg.sender.call{value: amount}("");  // external call BEFORE state update
    require(ok);
    balances[msg.sender] -= amount;  // too late
}

// FIXED: checks-effects-interactions
function withdraw(uint amount) external nonReentrant {
    require(balances[msg.sender] >= amount);
    balances[msg.sender] -= amount;  // state FIRST
    (bool ok,) = msg.sender.call{value: amount}("");
    require(ok);
}
```

### Read-only reentrancy (Curve Finance pattern)
- `view` function reads reserves mid-callback → stale price
- Fix: use `nonReentrant` on view functions used as oracles, or check `_locked` flag

## Access Control (SWC-105)

```solidity
// VULNERABLE — unprotected initialize
function initialize(address _owner) external {
    owner = _owner;  // anyone can call after deployment
}

// VULNERABLE — wrong modifier
function setFee(uint fee) external onlyAdmin {  // but admin = address(0) initially
    protocolFee = fee;
}

// FIXED
bool private _initialized;
function initialize(address _owner) external {
    require(!_initialized, "already init");
    _initialized = true;
    owner = _owner;
}
```

## Oracle Manipulation (flash loan vector)

```solidity
// VULNERABLE — spot price from AMM reserves
function getPrice() public view returns (uint) {
    (uint r0, uint r1,) = pair.getReserves();
    return r0 * 1e18 / r1;  // manipulable in same block
}

// FIXED — Uniswap V3 TWAP
function getTWAP(uint32 secondsAgo) public view returns (uint) {
    (int56[] memory ticks,) = pool.observe([secondsAgo, 0]);
    int56 tickDiff = ticks[1] - ticks[0];
    int24 avgTick = int24(tickDiff / int56(int32(secondsAgo)));
    return TickMath.getSqrtRatioAtTick(avgTick);
}
```

## ERC-4626 Inflation Attack

```
1. Vault has 0 shares, 0 assets
2. Attacker mints 1 share (deposits 1 wei)
3. Attacker donates 1e18 tokens directly to vault (not via deposit)
4. sharePrice = (1e18 + 1) / 1 = 1e18 per share
5. Victim deposits 1e18 - 1 tokens → gets 0 shares (rounds down)
6. Attacker redeems 1 share → gets 2e18 - 1 tokens
```

Fix: virtual shares (add 1e3 offset to supply and assets on first mint) — OpenZeppelin v5 does this.

## Signature Replay (SWC-121)

```solidity
// VULNERABLE — no nonce, no expiry
function execute(bytes memory sig, address to, uint value) external {
    bytes32 hash = keccak256(abi.encodePacked(to, value));
    require(recover(hash, sig) == owner);
    (bool ok,) = to.call{value: value}("");
}

// FIXED — EIP-712 with nonce + deadline
struct Transfer {
    address to;
    uint value;
    uint nonce;
    uint deadline;
}
bytes32 constant TYPE_HASH = keccak256("Transfer(address to,uint256 value,uint256 nonce,uint256 deadline)");

function execute(Transfer calldata t, bytes memory sig) external {
    require(block.timestamp <= t.deadline, "expired");
    require(t.nonce == nonces[owner]++, "bad nonce");
    bytes32 digest = _hashTypedDataV4(keccak256(abi.encode(TYPE_HASH, t.to, t.value, t.nonce, t.deadline)));
    require(ECDSA.recover(digest, sig) == owner, "bad sig");
    (bool ok,) = t.to.call{value: t.value}("");
    require(ok);
}
```

## Proxy Storage Collision (SWC-124)

```
Proxy slot 0: _implementation (admin's storage)
Implementation slot 0: owner (user's storage)
→ writing owner overwrites _implementation

Fix: Use EIP-1967 specific slots
bytes32 constant IMPL_SLOT = 0x360894a13ba1a3210667c828492db98dca3e2076;
```

## Common SWC → CWE Mapping

| SWC | Name | CWE |
|-----|------|-----|
| SWC-100 | Function Default Visibility | CWE-284 |
| SWC-101 | Integer Overflow/Underflow | CWE-190 |
| SWC-105 | Unprotected Ether Withdrawal | CWE-284 |
| SWC-106 | Unprotected SELFDESTRUCT | CWE-284 |
| SWC-107 | Reentrancy | CWE-841 |
| SWC-110 | Assert Violation | CWE-670 |
| SWC-112 | Delegatecall to Untrusted Callee | CWE-829 |
| SWC-115 | Authorization via tx.origin | CWE-290 |
| SWC-121 | Missing Protection against Signature Replay | CWE-294 |
| SWC-124 | Write to Arbitrary Storage Location | CWE-123 |
| SWC-136 | Unencrypted Private Data On-Chain | CWE-312 |
