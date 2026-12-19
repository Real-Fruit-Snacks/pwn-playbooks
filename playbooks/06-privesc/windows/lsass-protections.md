# LSASS protections and credential-access decisions

- [ ] Use a disposable Windows VM with snapshots; do not disable PPL, Credential Guard or endpoint protections on a target to make a technique work

## Record the before-state
- [ ] Windows build, architecture, Secure Boot, VBS, PPL, Credential Guard, endpoint products and current token privileges
- [ ] Establish whether the objective needs existing LSASS secrets, future logons, local SAM material, delegated credentials or a different identity store
Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Lsa' -Name RunAsPPL -ErrorAction SilentlyContinue
Get-CimInstance -ClassName Win32_DeviceGuard -ErrorAction SilentlyContinue
whoami /priv
- [ ] Test the ordinary read/dump workflow once and preserve its process-access, handle, module, privilege and file-creation telemetry

## PPL is not an integrity level
- [ ] Protected Process Light enforces a protection level separate from administrator rights and Medium/High/System integrity
- [ ] SYSTEM does not automatically bypass a higher protected-process level
- [ ] Registry changes can require reboot and may be constrained by Secure Boot; changing them alters the target's security posture
- [ ] Kernel or driver tampering adds signature, stability and restoration risk; unloading a driver may not restore the process's previous protection state

## Credential Guard changes the secret location
- [ ] Credential Guard uses VBS: LSASS remains in the normal OS while sensitive operations and secrets move to the isolated lsaiso context
- [ ] Ordinary LSASS memory access therefore does not yield the same NT hashes or Kerberos material as an unprotected host
- [ ] Disabling Credential Guard can require registry and boot changes and is not an OPSEC-safe default
- [ ] An SSP or authentication-time hook targets new credentials rather than secrets already isolated; it introduces registration or memory-modification artifacts

## Choose sidestep, bypass, or another source
- [ ] Sidestep: pursue local SAM, saved credentials, DPAPI, delegated authentication or another authorized identity path without touching the control
- [ ] Bypass: document the exact driver/SSP/registry prerequisite, resulting telemetry and complete restoration before testing it
- [ ] Capture at logon: distinguish persistent SSP registration from in-memory hooks and the process writes each requires
- [ ] Direct syscalls or a LOLBin changes one API/process signature, not LSASS's underlying sensitivity

## Detection and restoration
- [ ] Review Sysmon process access, special privileges, process creation, image loads and dump-like file creation
- [ ] Restore registry, boot, driver and service state exactly; reboot when the tested control requires it and verify normal logon
- [ ] Remove every dump and driver file and confirm protection is actually restored, not merely the helper unloaded
- [ ] General credential collection: :Pb windows-creds and :Pb dpapi; kernel-driver research stays in :Pb driver-research
