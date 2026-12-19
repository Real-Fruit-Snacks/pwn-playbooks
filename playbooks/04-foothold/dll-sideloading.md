# DLL sideloading and proxying

- [ ] Test only a trusted application and files I am authorized to modify; preserve the original package and a clean VM snapshot

## Prove the resolution path
- [ ] Use ProcMon, a debugger or loader diagnostics to show the executable requesting the named DLL from a location I control
- [ ] Distinguish a missing DLL from sideloading an existing dependency; do not assume a NAME NOT FOUND result is exploitable
- [ ] Check static imports versus delayed or dynamic resolution, architecture, search order and any safe-DLL-search settings
- [ ] Confirm the application starts normally with the original DLL before changing anything

## Preserve required exports
On a development host:
dumpbin /exports THE-ORIGINAL.dll > original-exports.txt
Get-AuthenticodeSignature THE-ORIGINAL.dll | Format-List
Get-FileHash THE-ORIGINAL.dll -Algorithm SHA256
- [ ] Compare the export names, ordinals, calling conventions and expected resources with the proxy
- [ ] Forward required functions to the renamed original or implement their exact behavior; missing exports can crash an otherwise correct loader
- [ ] Keep DllMain minimal: loader lock makes process creation, extra DLL loads, COM setup and blocking waits unsafe
- [ ] Move substantial work to a controlled export or later notification without breaking the host's timing or return semantics

## Build and review
- [ ] Keep source, original DLL, proxy DLL, exported map and final package hashes in one build record
- [ ] Metadata, timestamps and copied resources change appearance only; they do not establish trust
- [ ] A copied or invalid signature is not a valid publisher signature; verify it rather than claiming otherwise
Get-AuthenticodeSignature THE-PROXY.dll | Format-List Status,StatusMessage,SignerCertificate
signtool verify /pa THE-PROXY.dll
- [ ] Test startup, ordinary function, shutdown and error paths, not just payload execution

## Detection review
- [ ] Signed host loading an unusual or low-prevalence DLL
- [ ] Load from Downloads, a user-writable directory or an unexpected relative path
- [ ] Export/resource anomalies, invalid signatures, memory permission changes and unusual child processes
- [ ] Correlate file creation, module load and callback behavior; no single cosmetic feature proves stealth

## Deliver and clean up
- [ ] Include the trusted executable, proxy, renamed original and every required dependency in the test package
- [ ] Test the actual trigger and callback on a representative isolated VM; do not upload the payload to a public sample service
- [ ] Remove the proxy and restore the original DLL and registration/path state; verify the host works after cleanup
- [ ] .NET host instead of native: :Pb clickonce-appdomain; broader payload testing: :Pb av-evasion
