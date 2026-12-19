# Entra ID identity and device workflows

- [ ] Not on the OSCP exam: cloud-tenant work is kept out as a safe reading; tenant, users, applications and permitted actions must be explicitly in scope

## Establish identity and device state
- [ ] Distinguish Entra registered, joined and hybrid-joined devices; they expose different management and token paths
- [ ] Record tenant, device/user identity, join type, TPM protection, roles and current Conditional Access context
dsregcmd /status
- [ ] Separate application registration, service principal, delegated permission, application permission, Azure RBAC and Entra directory roles
- [ ] PIM eligibility is not permanent role assignment; record activation scope, duration, approval and audit state

## Token taxonomy and logging
- [ ] Access tokens target resources; refresh tokens mint new access tokens and create redemption telemetry
- [ ] PRT supports device SSO and may be TPM protected; FOCI family refresh behavior depends on first-party client relationships
- [ ] Do not assume one fixed useful lifetime: renewal, client binding, CA, CAE and resource policy all matter
- [ ] Microsoft Graph and legacy AAD Graph have different endpoints and logging; legacy does not mean unlogged

## Enumeration and application review
- [ ] AzureHound uses Microsoft Graph and produces BloodHound-compatible data; ROADrecon uses ROADtools and the legacy API
- [ ] ROADtx supports token inspection and authentication workflows; review only the token files belonging to the authorized account
roadtx describe
roadrecon -h
- [ ] Inspect role assignments, group membership, application credentials, owners and script-bearing management features before attempting privilege changes
- [ ] Record sign-in, Graph, directory and management-plane logs for each action

## Device-code and PRT paths
- [ ] Device-code phishing uses a real Microsoft authentication flow; MFA can be satisfied while tokens are issued to the requesting session
- [ ] Dynamic delivery starts code expiration closer to user interaction; client, resource, location and consent display still matter
- [ ] Exporting a PRT/session key depends on accessible non-TPM material; a protected PRT is instead used through supported Windows/WAM flows on the device
- [ ] Do not treat use-in-place as proof that the TPM key was extracted

## Clean up and next
- [ ] Remove rogue devices, added client secrets, added group memberships and activated roles created for the exercise
- [ ] Delete token caches and browser-injected cookies without removing pre-existing credentials
- [ ] Managed-endpoint execution continues in :Pb intune; on-premises certificate and identity paths are in :Pb adcs and :Pb shadow-credentials
