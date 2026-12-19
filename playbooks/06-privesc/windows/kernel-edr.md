# Kernel EDR components and callback research

- [ ] Kernel research belongs in a disposable VM with kernel debugging and snapshots; enumeration is not authorization to suppress callbacks or unload drivers

## Build the mental model
- [ ] User-mode APIs request work; native syscalls cross into the kernel, which initializes process state and performs I/O
- [ ] EPROCESS/KPROCESS/PEB and IRP layouts are version-specific; use symbols and current type information rather than copied offsets
- [ ] Native calls commonly use ntdll; GUI paths can involve win32u, so not every API follows the same route
- [ ] Process, thread, image, registry, object and filesystem events can all feed different security components

## Inventory minifilters and drivers
fltmc
In a prepared WinDbg kernel session:
!fltkd.filters
!fltkd.volumes
!fltkd.filter THE-FILTER-ADDRESS
!fltkd.portlist THE-FILTER-ADDRESS
- [ ] Record frames, volumes, instances, altitudes, filter objects and communication ports before choosing a target
- [ ] Minifilters register with Filter Manager and receive pre/post operation callbacks; traditional WDM/KMDF drivers handle IRPs directly
- [ ] Altitude affects filter ordering, not a security guarantee or permission to tamper

## Trace registration and communication
- [ ] Statically locate DriverEntry, FltRegisterFilter, registration structures, FltStartFiltering and FltCreateCommunicationPort
- [ ] Apply FLT_REGISTRATION, operation-registration and callback types carefully; a wrong structure version can make decompilation misleading
- [ ] Pre-operation runs before the filesystem and post-operation after it; each has defined signatures and completion semantics
- [ ] IOCTL device/function/method/access fields and filter-port message formats require separate analysis

## Discover callbacks
- [ ] PEB KernelCallbackTable applies only to compatible processes and is not a universal EDR callback list
- [ ] Process-notify arrays contain encoded callback blocks, not raw function pointers; decode them before resolving symbols
- [ ] Extension tables and driver-specific registrations require their own path
- [ ] Compare static cross-references, WinDbg decoding and GUI tools; callback entries can change as drivers load/unload

## Inspect ports and buffers safely
- [ ] Resolve port object names, security descriptors and user-mode client handles before attempting any connection
- [ ] Switch to the owning process context before inspecting a user buffer; an empty buffer may mean no active message
- [ ] Use breakpoints to observe actual messages and never infer a protocol from one quiet sample

## Clean up and evidence
- [ ] Keep a debugger command log with build, symbols, addresses, structure assumptions and dynamic confirmation
- [ ] Detach cleanly and restore the target snapshot if testing changed driver or callback state
- [ ] Static reversing continues in :Pb persistence-research and :Pb driver-research
