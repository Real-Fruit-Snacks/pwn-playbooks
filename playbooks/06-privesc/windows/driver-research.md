# Windows driver vulnerability research

- [ ] Use only owned or intentionally vulnerable drivers in isolated VMs; a fuzz crash can make the host unbootable and is not proof of exploitability

## Preserve provenance and before-state
- [ ] Record driver source, version, architecture, hashes, signature state, Windows build and any known-vulnerable designation
- [ ] Use LOLDRIVERS and reputable research as leads; independently verify the exact sample rather than trusting a mirror or filename
- [ ] Snapshot the target, configure crash collection and kernel debugging, and keep a known-good driver/service configuration
- [ ] Start with ordinary service/file misconfigurations before vulnerability research: :Pb services and :Pb windows-kernel

## Select an analysis method
- [ ] Manual review for deep context, scripted static checks for repeatable API patterns, fuzzing for malformed inputs, symbolic execution for dangerous states
- [ ] Common classes: buffer/integer overflow, UAF, race/TOCTOU, type confusion, unsafe user pointers and arbitrary read/write primitives
- [ ] IOCTL review must include device access, input/output lengths, buffering method, object lifetime and user-address validation
- [ ] Analyzer agreement is useful but still only a candidate; LLM-generated paths require instruction-level verification

## Use ioctlance in a contained workflow
Review the exact fork's help and use its Docker/isolated environment:
docker build -t ioctlance-lab .
docker run --rm -it -v "$PWD":/work ioctlance-lab
# Inside the container, using the reviewed interface:
python3 analysis/ioctlance.py -h
- [ ] Pin the analyzer fork/commit and record whether the interface is the original script or the newer uv/JSON interface
- [ ] Run against a small driver set first and preserve the JSON/output, target hashes and analysis settings
- [ ] Do not load every candidate driver onto the analysis host; static/symbolic analysis and live driver testing are separate stages

## Validate a candidate
- [ ] Reproduce the reachable path and identify exact device, IOCTL, input structure and privilege
- [ ] Confirm buffer sizes and pointer use in Binary Ninja or WinDbg, then capture and analyze the crash
- [ ] Distinguish denial of service from a controllable read/write or other useful primitive
- [ ] Build the smallest harmless proof needed and test across intended driver/Windows versions
- [ ] Keep exploitation and token manipulation out of any environment not explicitly approved for it

## Clean up and report
- [ ] Stop/remove the test driver service and proof binaries, restore the snapshot and verify normal boot
- [ ] Record provenance, analyzer settings, static path, crash evidence, exploitability limits and restoration
- [ ] For EDR-specific registration and communication analysis, use :Pb kernel-edr
