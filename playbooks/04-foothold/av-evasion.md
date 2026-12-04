# Antivirus evasion in the lab

- [ ] OSCP one-target limit: a Meterpreter payload used with any technique below still spends my one Metasploit target; a plain reverse shell does not

## Baseline on my own VM
- [ ] A disposable Windows VM I own, a snapshot, the same architecture as the target and a listener on my isolated lab network
- [ ] The unmodified payload proved functional first; evasion work on a broken payload proves nothing
Get-MpComputerStatus | Select-Object AntivirusEnabled, RealTimeProtectionEnabled
Get-MpThreatDetection | Select-Object -First 10
On Kali, before and after each change:
sha256sum THE-PAYLOAD
- [ ] Defender settings changed only on my disposable VM to establish a baseline, never disabled on a target to make an attack work
- [ ] One variable changed per test, with the file hash, time, detection name and callback result recorded

## Work out what was detected
- [ ] Detection when the file is written: static content or reputation; when executed: behaviour, memory or a callback; later: a scheduled or response scan
- [ ] Architecture, staged against stageless payload, executable format and listener checked before assuming antivirus was the cause
- [ ] Default templates and obvious PowerShell strings are expected to be known; another encoder pass is not an antivirus strategy
- [ ] A functional benign carrier tested separately from the payload, so an incompatibility is not mistaken for detection
- [ ] Payload construction and the plain-shell options are in :Pb msfvenom and :Pb shells

## Shellter on Kali
Shellter repackages shellcode into a native 32-bit Windows executable while preserving the original application's code path. Kali's package uses Wine:
sudo dpkg --add-architecture i386
sudo apt update
sudo apt install -y shellter wine32
shellter -h
- [ ] Only a legitimate 32-bit PE application I am allowed to modify; the original kept unchanged and its licence respected
cp THE-ORIGINAL.exe shellter-input.exe
shellter
- [ ] In the current interactive build, select the operation mode, shellter-input.exe, the payload and Stealth Mode by reading its prompts; use shellter -h rather than assuming flags from another release
- [ ] The output first run on the isolated VM with the listener ready; both the callback and the carrier's normal function checked
- [ ] No public online multi-scanner: uploading a payload discloses it and burns its usefulness
- [ ] Commercial Shellter editions and other commercial tools stay out of the exam; the current official rules take priority over this lab note

## A result worth trusting
- [ ] The same output tested more than once from a clean snapshot, with the exact callback and any crash or missing function noted
- [ ] No callback with no alert: egress, architecture, listener and payload pairing checked again before another evasion change
- [ ] Detection on the authorized target recorded as a finding; no Defender exclusion, AMSI patch, security-service stop or log deletion performed to hide it
- [ ] Every uploaded payload and helper removed during cleanup, and the report names the payload source, build command and changes needed to reproduce it

## Next
- [ ] A working shell upgraded and forwarded with :Pb shells, :Pb ssh-tunnels or :Pb port-forwarding
- [ ] A payload delivered through a document also needs the carrier and user-interaction checks in :Pb phishing-payloads
