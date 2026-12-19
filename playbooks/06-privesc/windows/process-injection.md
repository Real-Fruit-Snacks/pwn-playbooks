# Process injection and reflective loading

- [ ] Advanced lab material: compare techniques by memory, module, thread and kernel telemetry, not only by whether execution succeeds

## Classic DLL injection
- [ ] The usual chain opens a target process, allocates/writes memory, resolves a loader and creates a remote thread
- [ ] A DLL path on disk and a loaded module in the target are expected artifacts
- [ ] Review OpenProcess rights, remote memory permissions, WriteProcessMemory, CreateRemoteThread and the parent/child relationship
- [ ] Keep the test payload benign and confirm the host continues normally after the proof

## Reflective DLL injection
- [ ] A custom loader maps the image without the normal disk-based Windows loader
- [ ] It must resolve imports, copy sections, apply relocations and invoke the entry point correctly
- [ ] Manual mappings and PE-like structures remain visible in memory; fileless does not mean artifact-free
- [ ] Keep substantial work out of DllMain because loader-lock constraints still matter

## Shellcode reflective injection
- [ ] Position-independent code carries the loading logic and reduces standard PE/module artifacts
- [ ] Shellcode, executable memory, remote writes and thread creation remain detection opportunities
- [ ] Compare local with remote execution: cross-process behavior can generate additional threat-intelligence events
- [ ] Avoid RWX where the design permits and record every permission transition and buffer cleanup

## User-defined reflective loaders
- [ ] A UDRL replaces a C2 framework's default reflective loader to control mapping and initialization behavior
- [ ] Test against the exact framework and implant version; loader compatibility is not established by a standalone build
- [ ] A custom loader changes signatures, not the underlying memory, callback or network behavior

## Compare and clean up
- [ ] Record disk writes, module lists, private memory, page permissions, thread start addresses and call stacks for each method
- [ ] Stop test threads, free allocated memory, restore protections and close process handles
- [ ] DLL host preservation: :Pb dll-sideloading; .NET alternative: :Pb dotnet-tradecraft; kernel visibility: :Pb kernel-edr
