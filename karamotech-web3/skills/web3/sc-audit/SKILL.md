# /sc-audit — Smart Contract Security Audit

Perform a full security audit of a Solidity smart contract.

## Usage
```
/sc-audit <contract_address_or_paste_code>
/sc-audit 0xAbCd... --chain mainnet
/sc-audit --file ./contracts/Vault.sol
```

## Phase 1 — Recon

```bash
# Fetch and decompile verified source from Etherscan
cast etherscan-source $CONTRACT_ADDRESS --chain mainnet -d ./audit_target/

# Get ABI
cast abi $CONTRACT_ADDRESS --chain mainnet

# Check proxy pattern
cast storage $CONTRACT_ADDRESS 0x360894a13ba1a3210667c828492db98dca3e2076  # EIP-1967 impl slot
cast storage $CONTRACT_ADDRESS 0x7050c9e0f4ca769c69bd3a8ef740bc37934f8e2f  # EIP-897 impl slot

# Get all past transactions
cast logs --from-block 0 --to-block latest --address $CONTRACT_ADDRESS
```

## Phase 2 — Automated Scanning

```bash
# Slither full run
slither $CONTRACT_ADDRESS --etherscan-apikey $ETHERSCAN_API_KEY \
  --detect all \
  --print human-summary,contract-summary,call-graph

# Slither targeted checks
slither . --detect reentrancy-eth,reentrancy-no-eth,reentrancy-benign
slither . --detect unprotected-upgrade,suicidal,backdoor
slither . --detect arbitrary-send-eth,arbitrary-send-erc20
slither . --detect oracle-access-control,price-oracle

# Mythril symbolic execution
myth analyze $CONTRACT_FILE --solv 0.8.19 -t 3 --max-depth 12
myth analyze $CONTRACT_FILE --mode quick  # faster pass

# Echidna fuzzing
# echidna.yaml:
#   testMode: property
#   seqLen: 100
#   testLimit: 50000
echidna-test . --config echidna.yaml --contract $CONTRACT_NAME
```

## Phase 3 — Manual Review Checklist

### Access Control
- [ ] All state-changing `external`/`public` functions have appropriate modifiers
- [ ] `initialize()` is protected — cannot be called twice or by anyone
- [ ] Role assignments (`grantRole`) are restricted and logged
- [ ] Admin functions are behind timelock or multisig
- [ ] `tx.origin` not used for auth (use `msg.sender`)

### Reentrancy
- [ ] All external calls follow checks-effects-interactions
- [ ] `ReentrancyGuard` on functions that send ETH or call untrusted contracts
- [ ] Read-only reentrancy: view functions used as price oracles are not manipulable mid-call

### Arithmetic
- [ ] Solidity <0.8.0: all arithmetic uses SafeMath
- [ ] Division before multiplication (precision loss)
- [ ] Unchecked blocks — verify no overflow is possible

### Oracle
- [ ] Spot price vs TWAP — flash loan window
- [ ] Single oracle vs multi-oracle aggregation
- [ ] Chainlink stale price check: `require(updatedAt > block.timestamp - 3600)`
- [ ] Manipulable reserve ratios (AMM-based oracles)

### Flash Loans
- [ ] Any single-block state assumption that can be broken
- [ ] Collateral value check uses TWAP not spot
- [ ] Callback functions (onFlashLoan) are access-controlled

### Proxies
- [ ] Storage layout identical between proxy and implementation
- [ ] No constructor logic in implementation (use initializers)
- [ ] Upgrade function behind timelock + multisig
- [ ] Implementation cannot `selfdestruct` itself

### Signatures
- [ ] EIP-712 domain separator includes `block.chainid`
- [ ] Nonces are incremented after use
- [ ] Signatures expire (`deadline` parameter)
- [ ] No `ecrecover` returning `address(0)` accepted

## Phase 4 — PoC Development (Foundry)

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

import "forge-std/Test.sol";
import "../src/VulnerableVault.sol";

contract ReentrancyPoC is Test {
    VulnerableVault vault;
    AttackContract attacker;

    function setUp() public {
        // Fork mainnet at specific block
        vm.createSelectFork(vm.envString("ETH_RPC_URL"), 19_000_000);
        vault = VulnerableVault(VAULT_ADDRESS);
        attacker = new AttackContract(address(vault));
    }

    function testReentrancyDrain() public {
        uint256 initialBalance = address(vault).balance;
        vm.deal(address(attacker), 1 ether);

        attacker.attack{value: 1 ether}();

        assertGt(address(attacker).balance, initialBalance, "Drain failed");
        emit log_named_uint("Drained", address(attacker).balance);
    }
}
```

```bash
# Run PoC against mainnet fork
anvil --fork-url $ETH_RPC_URL --fork-block-number 19000000 &
forge test --match-test testReentrancyDrain -vvvv --fork-url $ETH_RPC_URL
```

## Output Format

For each finding:
```
[CRITICAL/HIGH/MEDIUM/LOW/INFO] Finding Title
Contract: VulnerableVault.sol
Function: withdraw(uint256)
Line: 42

Description:
<root cause explanation>

Impact:
<worst-case impact and funds at risk>

PoC:
<Foundry test or step-by-step>

Remediation:
<code diff or specific fix>

References:
CWE-XXX, SWC-XXX, ATT&CK: Impact / Exfiltration
```
