# Windows access tokens and named pipes

- [ ] Work with tokens only on authorized hosts; verify the logon type and intended resource before assuming a token is usable

## Read the token, not just the username
- [ ] Identify user/group SIDs, privileges present versus enabled, integrity level, logon session and whether the token is primary or impersonation
- [ ] Interactive, network, batch, service and new-credentials logons have different profiles and delegation behavior
- [ ] A network logon can be valid without an interactive profile or Kerberos TGT
- [ ] UAC filtering and network restrictions are separate questions; local administrator membership does not guarantee the intended remote action
whoami /user
whoami /groups
whoami /priv
- [ ] For Kerberos work, check the ticket and logon session rather than expecting a password-hash-derived network token to supply one

## Theft, creation and impersonation
- [ ] Token theft duplicates an existing token from a process; token creation uses Windows logon APIs to produce a new one
- [ ] Typical theft operations include OpenProcess, OpenProcessToken, DuplicateTokenEx and ImpersonateLoggedOnUser or CreateProcessWithTokenW
- [ ] Creating a process as another user may require different privileges and a different logon type from merely impersonating a thread
- [ ] Use an isolated logon session for ticket manipulation so the operator's existing TGT is not overwritten unnecessarily

## Named-pipe impersonation
- [ ] The elevated server creates a pipe and a client connects; the server can then impersonate the client and duplicate/use the resulting token
- [ ] SeImpersonatePrivilege and the appropriate server context are prerequisites; an ordinary medium-integrity process is not enough
- [ ] Validate the client identity before using its token and keep pipe names, ACLs and process ownership deliberate
- [ ] Do not confuse a successful pipe connection with successful impersonation or a useful remote logon

## UAC relationship
- [ ] A standard administrator logon normally has a filtered token and a separate full administrative token
- [ ] Service execution may already start elevated, which explains why it does not show the same consent flow
- [ ] Auto-elevate and per-user class hijacks are version-specific and heavily signatured; :Pb uac-bypass covers the basic workflow

## Clean up and evidence
- [ ] Revert impersonation, close token/process/pipe handles, and remove any sacrificial logon sessions or ticket caches
- [ ] Record source process, token origin, logon type, integrity, target resource and every privilege used
- [ ] If the goal is remote execution, continue with :Pb lateral-movement; for credential access review :Pb lsass-protections
