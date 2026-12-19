# EDR telemetry and application-control research

- [ ] Methodology over one-off bypasses: identify the detecting source first and never disable a sensor on the target to make the test pass

## Map the defensive stack
- [ ] WDAC/AppLocker policy and mode, ASR rules, MDE/EDR, AMSI providers, Sysmon, ETW, identity and XDR sources
- [ ] A product being installed does not prove enforcement or useful detections; capture actual policy and observed response
- [ ] Bypassing one layer exposes the action to the next: application control, behavioral blocking, endpoint telemetry and identity correlation
Get-MpComputerStatus | Format-List
Get-CimInstance -Namespace root\Microsoft\Windows\DeviceGuard -ClassName Win32_DeviceGuard -ErrorAction SilentlyContinue
logman query providers
fltmc

## Application control and AMSI
- [ ] Review publisher, path, hash, managed-installer and explicit block rules; allowed signed apps and development tools can become execution proxies
- [ ] Electron, MSBuild, debuggers and script hosts have their own child-process, module and command-line artifacts
- [ ] AMSI consumers submit buffers/strings to registered providers; memory patching, load prevention and alternate channels each create different evidence
- [ ] An AMSI-provider registration for persistence is not automatically an AMSI bypass; other providers can continue scanning

## User-mode hooks and ETW
- [ ] Compare in-memory and on-disk function bytes to identify inline detours and trampolines, matching build and architecture first
- [ ] Restoring bytes removes one hook, not ETW, kernel callbacks, minifilters, identity logs or behavioral correlation
- [ ] Controllers manage ETW sessions, providers emit events and consumers process them; user-mode event writing differs from kernel-only threat intelligence
- [ ] Account for hook inception when the APIs used to inspect or restore hooks are themselves hooked

## Syscalls and spoofing
- [ ] Direct/indirect syscalls bypass selected user-mode hooks but introduce syscall-origin, call-stack and version-resolution evidence
- [ ] Static syscall numbers are version-dependent; dynamic resolution still does not hide kernel notifications
- [ ] Parent-process and command-line spoofing alter selected process parameters while kernel process events can expose inconsistencies
- [ ] A trusted administrative path or another in-scope platform may be safer than tampering with a sensor

## Review and clean up
- [ ] Change one behavior at a time and capture the new artifacts, including host stability and timing
- [ ] Restore original bytes, policies, drivers and services exactly; remove test payloads and restore the clean snapshot when appropriate
- [ ] User-mode implementation: :Pb process-injection; kernel sources and callbacks: :Pb kernel-edr
