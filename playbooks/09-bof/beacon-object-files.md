# Beacon Object File development

- [ ] This is BOF/COFF development, not the stack buffer-overflow playbook in :Pb bof; use a development VM and the exact target C2 loader for final testing

## Decide whether a BOF fits
- [ ] A BOF is a COFF object prepared for an in-process loader, not a standalone PE executable
- [ ] Best fit: focused native post-exploitation tasks with small inputs/outputs and no large dependency graph
- [ ] Benefits can include in-process execution, no managed runtime and compatible Beacon APIs; engineering and debugging cost is real
- [ ] Define input, output, error behavior, runtime duration and cleanup before writing code

## Build with the template and dynamic resolution
- [ ] Use the reviewed BOF Visual Studio template and framework headers; preserve its debug/mock structure
- [ ] Keep C linkage where required so the loader sees expected symbol names
- [ ] Map dynamic functions deliberately and check failed API calls rather than assuming resolution succeeded
- [ ] Avoid hardcoded structure offsets when a trusted version-specific header is available
- [ ] Use version-specific symbols such as _KUSER_SHARED_DATA only with an accurate layout and meaningful output mapping

## Test before loading into C2
- [ ] Use small GoogleTest cases for individual operations, argument packing, output formatting, host-dependent values and error paths
- [ ] A successful debug build or unit test does not prove release object layout, loader compatibility or target stability
- [ ] Test release output and the actual framework's inline execution on a disposable host
- [ ] Long-running work can block the implant; measure duration and ensure every buffer/handle is released

## Register a useful framework command
- [ ] Start with the framework's generic inline-execute path, then wrap the tested object in a small module/command
- [ ] Document the command's arguments, expected object filename/architecture, output and any host constraints
- [ ] Keep the object, source, test configuration and final SHA-256 together so the deployed file is reproducible
- [ ] Havoc setup is in :Pb havoc; broader execution trade-offs are in :Pb process-injection and :Pb edr-telemetry

## Clean up and iterate
- [ ] Remove test commands/modules and target-side objects after evidence is saved; terminate only the test agents created
- [ ] Revisit hardcoded values, host-dependent assumptions and one-shot behavior before considering operational use
