# Covert and iterative LDAP enumeration

- [ ] Authorized directory collection only: identity detections are studied in a lab, not disabled on the target

## Understand what is detected
- [ ] Review query volume, rate, bind behavior, source host/account, base DN, objectClass, requested attributes and sensitive object names
- [ ] Broad user/computer/group/trust queries, security descriptors, delegation data, key credentials and password attributes can each be classified separately
- [ ] SharpHound's default filters and output can be recognizable even with collection options intended to reduce noise
- [ ] Use available product documentation, source review or black-box lab evidence; do not assume a filter is unmonitored because it is syntactically different

## Establish the host and directory baseline
- [ ] Inventory endpoint and identity products before collection and note normal LDAP clients in the environment
- [ ] Confirm signing and channel-binding requirements; use LDAPS where supported and keep Kerberos FQDN/time correct
- [ ] Start with ordinary OUs and recently relevant objects rather than Domain Admins, AdminSDHolder or honey-account attributes
- [ ] Record each query and its intended question so no broad collection is performed merely because it is available

## Collect narrowly and iteratively
A representative filtered query, with values replaced for the authorized target:
proxychains pyldapsearch '<Domain>/<Username>:<Password>' -dc-ip <DCIP> \
  '(objectClass=user)' -base-dn 'OU=THE-ORDINARY-OU,<BaseDN>' \
  -attributes distinguishedName,lastLogon,logonCount,nTSecurityDescriptor \
  -ldaps -channel-binding
- [ ] Scope the base DN and request only attributes needed for the current relationship or question
- [ ] Resolve users, groups, computers and inbound object control iteratively instead of exporting the entire directory at once
- [ ] Pace queries and compare their shape with ordinary enterprise directory traffic; chunking does not make a sensitive attribute benign
- [ ] Avoid unnecessary description, adminCount, sAMAccountName or high-value-name probes where decoy behavior is suspected

## Offline collection and graph conversion
- [ ] AD Explorer snapshots can move analysis offline, but process execution and snapshot creation still create telemetry
- [ ] ADExplorerSnapshot or BOFHound can convert suitable collection into BloodHound JSON; validate required properties, especially security descriptors
bofhound -i /path/to/ldap-results/ --properties-level all --parser ldapsearch
- [ ] Import only the intended JSON into the lab BloodHound instance and preserve the original logs for reproducibility
- [ ] LDAP filter obfuscation, proxying or ADWS changes particular signals, not the directory authorization or target response

## Review and clean up
- [ ] Reproduce a default collector's detection in the lab SIEM and compare it with the manual collection's events
- [ ] Remove SOCKS sessions, ticket caches, snapshots, converted data and temporary logs after approved evidence is preserved
- [ ] Standard LDAP queries and broad collection remain in :Pb ldap; Kerberos use and host selection continue in :Pb lateral-movement
