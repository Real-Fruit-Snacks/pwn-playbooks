# AD forest trusts

- [ ] Not on the OSCP exam: advanced cross-forest trust abuse is kept out as a safe reading

## Map direction before choosing an attack
- [ ] The current domain, partner, trust type, direction, transitivity and trust attributes recorded separately for every trust
- [ ] Outbound from the current domain means its users can authenticate to the trusting partner; inbound means partner users can reach resources here
- [ ] Bidirectional is two one-way trusts; a trust supplies an authentication path, not automatic administrator rights
From a domain-joined Windows shell:
nltest /domain_trusts /all_trusts /v
Get-ADTrust -Filter * -Properties * | Format-List Name,Direction,TrustType,TrustAttributes,ForestTransitive,SIDFilteringQuarantined,SIDFilteringForestAware,TGTDelegation
With PowerView loaded as in :Pb domain-enum:
Get-DomainTrust | Format-List *
- [ ] BloodHound's domain trust map and ldapdomaindump's domain_trusts.html corroborate the topology
- [ ] ParentChild, TreeRoot and Shortcut are intra-forest; Forest and External are not the same security boundary
- [ ] Resolve every child, parent and forest-root DNS name, route to its DC and synchronize time before Kerberos work

## The rights that actually cross
- [ ] Trusted-domain users and groups in the partner's local groups, ACLs, SQL logins and linked-server mappings
- [ ] Credentials valid in the other domain tested against its own DC, not sprayed indiscriminately across trusts
nxc smb THE-TRUSTED-DC -u '<Username>' -p '<Password>' -d THE-TRUSTED-DOMAIN
- [ ] Existing service tickets, delegated credentials and sessions enumerated on hosts I already control
- [ ] A user from the trusted forest can retain rights explicitly assigned in this forest even when SID filtering works correctly

## Child domain to forest root
- [ ] Domain Admin in a child domain and a non-quarantined parent-child path; the domain is not a security boundary inside one forest
- [ ] The child krbtgt key and parent Enterprise Admins SID are required; raiseChild obtains and uses them in one workflow
At the pwn-broker prompt: tool install impacket.
impacket-raiseChild '<Domain>/<Username>:<Password>' -w raisechild.ccache
- [ ] <Domain> is the child FQDN and <Username> is its Domain Admin; all domains from child to forest root must resolve
- [ ] An NT hash instead of a password: -hashes ':<Hash>'; an AES key is preferable where RC4 is disabled
- [ ] The output includes parent credentials; a saved ticket is sensitive and must be protected
- [ ] For an optional immediate parent-host shell, add -target-exec <DCHost>; otherwise keep the result for :Pb lateral-movement
- [ ] KDC_ERR_TGT_REVOKED or filtered authorization data: verify this really is intra-forest and not quarantined; do not retry it as a generic forest-trust bypass

## Cross-forest: use a demonstrated path
- [ ] Forest trust permits transitive authentication between forests; External trust does not supply the same transitivity
- [ ] Forest-wide authentication, selective authentication and resource ACLs are separate gates: a valid login does not prove access to a chosen host
- [ ] A foreign privileged SID or ExtraSids entry is not expected to cross a filtering forest trust; SIDHistory relaxation and quarantine are explicit exceptions to verify
- [ ] A trust key can sign an inter-realm referral as an identity from the trusted domain, but SID filtering still controls the authorization data the relying forest accepts
A cross-forest MSSQL linked server is a concrete identity-mapping path:
impacket-mssqlclient '<Domain>/<Username>:<Password>@<DCHost>' -windows-auth
enum_links
EXEC ('SELECT SYSTEM_USER') AT [THE-LINKED-SERVER]
EXEC ('SELECT IS_SRVROLEMEMBER(''sysadmin'')') AT [THE-LINKED-SERVER]
- [ ] The remote login and sysadmin answer decide whether this path is useful; continue with :Pb mssql-impersonation and :Pb mssql
- [ ] Cross-forest TGT delegation is a separate trust attribute and attack prerequisite: prove it in trust output before choosing a capture-and-reuse chain
- [ ] A captured or delegated TGT represents its original identity and rights; it does not manufacture Enterprise Admin membership in the other forest

## If it fails
- [ ] name resolution, trust direction, routing and clock checked before credentials
- [ ] Access denied on one resource: test the intended identity and its explicit rights, not another forest-wide spray
- [ ] A parent-child ExtraSids method applied to a Forest or External trust is the wrong technique
- [ ] Linked server present but execution refused: inspect mapping, RPC-out and remote roles instead of assuming the trust is broken

## Evidence and clean up
- [ ] Trust output, effective identity, accessed resource and resulting rights captured for every hop
- [ ] Ticket caches, copied credentials and uploaded tooling removed; unset KRB5CCNAME after use
- [ ] No trust attributes, trust keys, SQL link mappings or SID filtering settings changed unless the approved plan requires it; restore every approved change exactly
- [ ] Domain-wide credential access leads to :Pb dcsync; forged-ticket details stay in :Pb golden-silver and :Pb sidhistory-adminsdholder
