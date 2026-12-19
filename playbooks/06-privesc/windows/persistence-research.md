# Persistence and COM research with ProcMon

- [ ] Use a representative VM and a harmless proof; a missing file or registry value is only a candidate until trigger, privilege and host behavior are proven

## Build a repeatable capture
- [ ] Choose an application with a predictable startup or privileged action and capture its normal baseline first
- [ ] Use ProcMon process/operation/path filters, boot logging where needed, and enough resources for the trace
- [ ] Include missing files/registrations and access-denied results; exclude paths you cannot legitimately write
- [ ] Interact with the application after startup to trigger delayed DLL loads and COM queries

## Triage candidates
- [ ] Determine whether the resource is required or optional and whether the same lookup occurs on a clean system
- [ ] Use Jump To/registry inspection to resolve CLSID, AppID, InprocServer32, LocalServer32, LaunchPermission, AccessPermission, Elevation and RunAs
- [ ] Record calling process, integrity, trigger timing, expected DLL/EXE and every writable location
- [ ] Inspect exports with dumpbin; fewer compatible exports usually means an easier proxy, not automatic suitability

## Prove the candidate safely
- [ ] Build a harmless proxy or registration change that preserves expected behavior and demonstrates the trigger
- [ ] Verify application startup, normal function and shutdown; repeated message boxes or callbacks are not a stable proof
- [ ] Choose execution timing deliberately: DllMain, exports, notifications and COM/RPC lifetime methods have different constraints
- [ ] Use a one-shot guard if repeated execution would create duplicate agents, and review that guard as an artifact too

## Compare user, elevated and remote opportunities
- [ ] HKCU autostart and per-user classes differ from HKLM, service, driver and system-wide persistence
- [ ] Boot-triggered code cannot assume networks, user profiles or every service is ready
- [ ] Laptop power state and untrusted networks can change scope; do not persist on portable devices unless the rules explicitly allow it
- [ ] Remote activation requires its own launch/access and identity review; local COM hijack does not prove remote permission

## Clean up and document
- [ ] Delete only registrations and files created for the test; restore original tasks, classes, security descriptors and application state
- [ ] Save the trace, candidate event, registration path, export map, trigger, privilege, telemetry and cleanup result
- [ ] Implementation details: :Pb com-dcom and :Pb advanced-persistence; kernel-level research: :Pb kernel-edr
