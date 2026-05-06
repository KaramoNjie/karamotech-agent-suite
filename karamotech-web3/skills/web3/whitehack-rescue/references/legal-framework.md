# White-Hat Legal Framework

## Authorization Documents

### Minimal Authorization Statement (get this in writing)
```
We, the [Protocol Name] security team, authorize [Researcher Name / Address]
to perform a white-hat rescue of funds held at contract [0xAddress] on
[network] on or before [date]. The researcher is authorized to drain funds
to the safe address [0xSafeAddress] using any necessary exploit technique.
All rescued funds are to be returned to [0xSafeAddress] immediately.

Signed: [Name], [Title], [Date]
PGP: [fingerprint or signature over this text]
```

## Jurisdiction Summary

| Country | Relevant Law | White-hat Protection |
|---------|-------------|---------------------|
| USA | CFAA (18 U.S.C. § 1030) | Authorization is complete defense |
| UK | Computer Misuse Act 1990 | Authorization + lack of criminal intent |
| EU | NIS2 Directive | Responsible disclosure encouraged |
| Singapore | Computer Misuse Act | Authorization required |

**Key principle**: In ALL jurisdictions, written prior authorization from the contract owner/protocol is the critical protection. Document everything.

## Bug Bounty Safe Harbor

These platforms provide legal safe harbor for in-scope research:
- **Immunefi**: Full legal protection for in-scope submissions
- **Code4rena**: Contest scope defines protection
- **Sherlock**: Audit contest rules define scope
- **HackerOne**: Platform provides some safe harbor via program policies

## On-Chain Evidence Preservation

```bash
# Sign a message proving intent before rescue
cast wallet sign "White-hat rescue of [protocol] authorized by [team]. Timestamp: $(date +%s)" \
  --private-key $WHITEHAT_KEY

# Publish intent on-chain before action
cast send 0x000000000000000000000000000000000000dEaD \
  --value 0 \
  --data $(cast --from-utf8 "RESCUE NOTICE: Authorized rescue of [protocol] by [researcher]. Disclosure: [email/timestamp]") \
  --rpc-url $RPC
```

## Responsible Disclosure Timeline Standards

| Standard | Disclosure Period |
|----------|------------------|
| Google Project Zero | 90 days |
| CERT/CC | 45 days |
| Immunefi | 90 days (critical), 60 days (high) |
| Common Web3 practice | 30–90 days depending on severity |

**Immediate public disclosure is warranted if:**
- Funds are actively being drained
- Protocol team is unresponsive after 48–72h and attack is imminent
- Protocol is already being exploited
