# Advanced Configuration Manager operations

- [ ] Authorized SCCM/ConfigMgr environment only: map management points, distribution points, site database, clients and administrative identities before testing
- [ ] Basic PXE, SharpSCCM and WSUS workflows remain in :Pb sccm-wsus; this note covers policy, local secrets and client-push analysis

## Discover with deliberate query choices
- [ ] Use SCCMHunter, LDAP and local client logs to identify site roles and relationships before touching management endpoints
- [ ] Inspect the tool's actual LDAP queries; broad description-field searches can trigger honey accounts
- [ ] Compare SOCKS-based discovery with local SharpSCCM triage so endpoint and network artifacts are understood separately
sccmhunter find -u '<Username>' -p '<Password>' -d '<Domain>' -dc-ip <DCIP>
sccmhunter show -all
- [ ] In real deployments, map remote distribution points and their replicated content rather than assuming one combined server

## Policy and secret retrieval
- [ ] Machine policies can contain Network Access Account credentials, collection variables and task-sequence secrets
- [ ] Access may require a domain computer credential, an existing client identity, local administrator rights or client certificates
- [ ] HTTP policy retrieval leaves IIS, registration and management-point logs; repeated new clients and duplicate hardware IDs stand out
python3 SCCMSecrets.py policies -mp http://THE-MANAGEMENT-POINT -u '<Computer>' -H '<Hash>' -cn 'THE-CLIENT-NAME'
- [ ] Local clients can retain secrets in the WMI repository and on disk; local collection is a different path from remote policy retrieval
- [ ] Distinguish the Network Access Account from client-push and task-sequence accounts; their rights are not interchangeable

## Client-push coercion
- [ ] Not on the OSCP exam: relay and coercion are kept out as a safe reading; OffSec's pages do not name them
- [ ] Client push can cause a management point to authenticate toward a chosen system; coercion success alone proves nothing about relay success
- [ ] Verify NTLM fallback, SMB signing, relay target, local privileges and the actual client-push installation account
- [ ] Preserve any relayed SOCKS connection details and do not assume the account's password is known or needed
- [ ] Arbitrary processes querying SCCM WMI or policy endpoints can stand out from normal CcmExec behavior

## OPSEC and cleanup
- [ ] Prefer existing client identities where authorized, but account for management-point logs and certificate use
- [ ] Restore any modified registry/WMI permissions and remove newly registered devices, relays, proxies and uploaded tools
- [ ] Record site roles, policy request, secret source, coerced identity, relay result and every restored setting
- [ ] Use recovered credentials through :Pb domain-enum and :Pb lateral-movement; certificate alternatives are in :Pb pkinit
