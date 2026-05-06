# STRIDE Reference Card

## Spoofing
**Definition:** Impersonating something or someone else.

| Example | Counter |
|---------|---------|
| JWT alg:none bypass | Enforce algorithm whitelist (RS256/ES256 only) |
| ARP spoofing | Dynamic ARP inspection, static entries |
| IP spoofing | Ingress/egress filtering (BCP38) |
| Phishing / BEC | DMARC + DKIM + SPF, MFA, FIDO2 |
| Session token theft | HttpOnly/Secure cookies, short expiry |
| OAuth impersonation | PKCE, redirect_uri validation |

## Tampering
**Definition:** Modifying data without authorization.

| Example | Counter |
|---------|---------|
| SQL injection | Parameterized queries, WAF |
| CSRF | CSRF tokens, SameSite=Strict |
| Man-in-the-middle | TLS everywhere, HSTS, cert pinning |
| File upload → webshell | Extension allowlist, content-type validation |
| Mass assignment | Explicit allowlist in model binding |
| S3 object tampering | Bucket versioning + MFA delete, strict ACLs |

## Repudiation
**Definition:** Performing actions that cannot be attributed.

| Example | Counter |
|---------|---------|
| Log deletion | Immutable log storage (CloudTrail, WORM S3) |
| Log injection | Structured logging with input sanitization |
| Shared credentials | Individual accounts, no shared passwords |
| API key sharing | Per-client credentials with audit trail |

## Information Disclosure
**Definition:** Exposing data to unauthorized parties.

| Example | Counter |
|---------|---------|
| Verbose error messages | Generic error pages in production |
| SSRF → internal metadata | Metadata endpoint blocking, IMDSv2 |
| IDOR | Object-level authorization on every endpoint |
| Directory listing | Disable autoindex |
| Secrets in env vars / code | Secrets manager, git-secrets pre-commit hook |
| JWT payload exposure | Encrypt payload if sensitive (JWE) |

## Denial of Service
**Definition:** Preventing legitimate access to a resource.

| Example | Counter |
|---------|---------|
| ReDoS | Timeout + non-backtracking regex engine |
| XML bomb / large payload | Request size limits |
| Slowloris | Timeouts, connection limits |
| Resource exhaustion | Rate limiting, autoscaling, circuit breakers |
| DNS amplification | Response rate limiting, BCP38 |

## Elevation of Privilege
**Definition:** Gaining capabilities beyond what is authorized.

| Example | Counter |
|---------|---------|
| SUID binary abuse | Audit SUID/SGID bits regularly |
| Sudo misconfiguration | Minimal sudo rules, no NOPASSWD on shells |
| Kubernetes RBAC escalation | Least-privilege roles, no wildcards |
| JWT privilege claim forgery | Server-side role lookup, never trust JWT claims alone |
| Path traversal → code exec | Chroot/jail, strict path canonicalization |
| Insecure deserialization → RCE | Allowlist deserializable types, avoid Java serialization |
