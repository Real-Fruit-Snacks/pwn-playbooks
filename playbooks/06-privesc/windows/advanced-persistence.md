# Advanced Windows persistence

- [ ] Authorized lab only: define trigger, required privilege, reliability, before-state, defensive evidence and exact restoration before choosing a method

## Choose by context, not novelty
- [ ] User logon, system boot, application start and security-product activity are different triggers with different readiness constraints
- [ ] HKCU startup and user shortcuts differ from HKLM services, drivers, AMSI providers and system-wide WMI subscriptions
- [ ] Run keys, services, COM and ClickOnce may be sufficient; a complex technique is not automatically better
- [ ] Assume dropped files and registry changes can be recovered and reviewed

## Registry-created scheduled tasks
- [ ] Direct TaskCache/registry creation avoids the standard task-registration path, not all artifacts
- [ ] Elevated registry access and a Task Scheduler service reload/restart are required
- [ ] Review registry, service-control and later task-execution events; do not call the result unlogged
- [ ] Save original task XML, security descriptor and service state; restore them and verify Task Scheduler and task behavior

## TypeLib and moniker loading
- [ ] TypeLib resolution has its own registry paths and can reference monikers, which locate, create or bind COM objects
- [ ] Windows Script Component monikers can introduce scriptlet retrieval/execution into that resolution flow
- [ ] This is not ordinary CLSID replacement; inspect the consuming application, exact TypeLib path, moniker type and script-host behavior
- [ ] Preserve the original TypeLib registration and any downloaded scriptlet for removal

## AMSI provider persistence
- [ ] A provider is a COM DLL implementing the expected antimalware-provider interface and registration exports
- [ ] Administrative registration, a sensible trigger and compatible interface methods are mandatory
- [ ] Registration and provider path are review points; repeated scans can also create uncontrolled repeated execution
- [ ] This is not inherently an AMSI bypass: other providers may continue to inspect content

## Other persistence research paths
- [ ] Existing LNK backdoors preserve original target/icon state for restoration
- [ ] Task security descriptors can hide or restrict management without stopping execution; do not leave administrators unable to manage the object
- [ ] Password filters, WSUS and early-boot drivers have high impact and require separate version, stability and authorization review

## Clean up and evidence
- [ ] Remove added tasks, TypeLib/moniker registrations, provider registrations, shortcuts and payloads; restore all original values
- [ ] Verify the intended trigger no longer executes and normal application/security-product behavior has returned
- [ ] Candidate discovery and ProcMon methodology: :Pb persistence-research; classic autoruns: :Pb scheduled-tasks
