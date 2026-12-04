# Windows privesc: symlink attacks

## The primitive has to match
whoami /priv
icacls "THE-WRITER-PATH"
icacls "THE-TARGET-PATH"
- [ ] NTFS file or directory symlink, directory junction or mount point, object-manager link, hard link and opportunistic lock written down as different mechanisms
- [ ] A real privileged consumer opens a predictable path under my influence, then reads, writes, deletes, renames or executes it; creating a link alone proves nothing
- [ ] The operation runs in the consumer's security context: a link does not let my own process read a protected target
- [ ] The path validation, link following, existence checks and time between check and use observed before any target is changed
- [ ] A disposable authorized proof with two files I own comes before a protected file, service configuration or executable

## Watch the privileged writer
ProcMon from https://learn.microsoft.com/sysinternals/downloads/procmon, on the authorized Windows test host:
procmon.exe /accepteula
- [ ] Filters set for the privileged process and for CreateFile, ReadFile, WriteFile, SetRenameInformationFile and close operations on the suspected path
- [ ] Process identity, Path, Desired Access, Create Disposition, Result and the exact sequence saved with the trace
- [ ] A fixed name in a writable location, a check-then-use gap, or a writer that follows reparse points marked; ACCESS DENIED and PATH NOT FOUND are clues, not automatic vulnerabilities
- [ ] Existing content, ACLs and hashes saved before the proof, and a repeatable harmless trigger identified

## Build the Project Zero tools from source
On a Windows build VM with Visual Studio and a C++ desktop workload:
git clone https://github.com/googleprojectzero/symboliclink-testing-tools.git
git -C symboliclink-testing-tools rev-parse HEAD
msbuild symboliclink-testing-tools\symboliclink-testing-tools.sln /p:Configuration=Release /p:Platform=Win32
- [ ] The upstream repository was archived on 2024-02-15; the commit hash, source changes and compiler used recorded, and untrusted prebuilt executables avoided
- [ ] The original solution targets Visual Studio 2013 and Win32; a modern toolset may need an explicit retarget, which belongs in the build record
- [ ] The resulting tools scanned and tested in the lab; CreateSymlink.exe and CreateNtfsSymlink.exe are not the same primitive

## Ordinary NTFS links and mount points
A standard file symlink, with the required create-symbolic-link privilege or an explicitly permitted Developer Mode configuration:
cmd /c mklink "C:\Users\Public\link.txt" "C:\Users\Public\target.txt"
A directory junction, which is not a file symlink:
cmd /c mklink /J "C:\Users\Public\junction" "C:\Users\Public\target-dir"
Project Zero equivalents:
CreateNtfsSymlink.exe "C:\Users\Public\link.txt" "C:\Users\Public\target.txt"
CreateMountPoint.exe "C:\Users\Public\junction" "C:\Users\Public\target-dir"
dir /AL C:\Users\Public
- [ ] CreateNtfsSymlink tries SeCreateSymbolicLinkPrivilege and then SeRestorePrivilege; insufficient privilege is not bypassed by calling its name
- [ ] CreateMountPoint directory target [printname] is the source syntax; the directory and target are under my control for the first proof
- [ ] Remote-to-local policy, filesystem support and the consumer's reparse-point handling checked instead of assuming every Windows path follows every link

## CreateSymlink: junction plus object-manager link
The archived source's basic syntax, for an empty link directory and a target file I own:
CreateSymlink.exe "C:\Users\Public\link-dir\proof.txt" "C:\Users\Public\target.txt"
- [ ] This does not require the ordinary NTFS symlink privilege when I can create the junction and access the object-manager directory; it is not a normal mklink file symlink
- [ ] By default the tool junctions link-dir to \RPC Control and creates an object-manager link named proof.txt to the native target path
- [ ] The link directory must be empty; an existing populated application directory cannot simply be replaced with this call
- [ ] The tool stays running and holds the link; press Enter only after the authorized writer has been triggered and the result recorded
- [ ] Direct opens can work while directory enumeration, GetLongPathName or canonicalization fails; match the consumer's actual call sequence in ProcMon
- [ ] Avoid -p for the first proof: it changes cleanup from handle-based removal to a persistent DOS-device definition

## A native object-manager-only proof
For an application that explicitly accepts a raw NT path:
CreateNativeSymlink.exe '\RPC Control\proof.txt' '\??\C:\Users\Public\target.txt'
- [ ] The consumer is given the matching \\?\GLOBALROOT\RPC Control\proof.txt path only if its accepted path syntax requires it
- [ ] Object-manager names are not NTFS files; dir, FindFirstFile and Linux ln -s are not equivalent checks
- [ ] The tool remains running until Enter removes the non-permanent link; the target file itself is unchanged unless a writer writes through the link

## Oplocks and the race window
SetOpLock.exe "C:\Users\Public\target.txt" rwd
BaitAndSwitch.exe "C:\Users\Public\race-dir\proof.txt" "C:\Users\Public\first.txt" "C:\Users\Public\second.txt" rwd
- [ ] SetOpLock target [rwdx]: r, w and d permit read, write and delete sharing; x requests an exclusive oplock
- [ ] BaitAndSwitch symlink target1 target2 [rwdx] creates the link, waits for access to target1 and changes the link to target2
- [ ] The oplock is held only as long as the authorized proof needs it; sharing flags and timing matched to the writer so the test does not hang the service
- [ ] ProcMon shows whether validation touched first.txt and the later write reached second.txt; a changed result without both events is not enough evidence

## Prove, then choose a safe target
- [ ] First proof: both destinations are new files I own, their original hashes are known, and the authorized writer's harmless marker reaches only the intended destination
- [ ] Real test: the privileged operation is named exactly, and the target is a file the service is designed to consume, not an arbitrary protected file I hope to read
- [ ] Writable-then-executed scripts, configs and programs checked against :Pb services and :Pb scheduled-tasks; mere file overwrite is not automatically code execution
- [ ] Original target bytes and ACL restored before any repeated attempt; no credential, private-key or destructive target used just to prove redirection

## Detection and cleanup
- [ ] Unexpected junctions, reparse points, object-manager links, oplock stalls and privileged writes to a new destination preserved in the ProcMon trace and notes
- [ ] BaitAndSwitch, SetOpLock, CreateSymlink and CreateNativeSymlink exited with their documented prompt so handles close and non-permanent links disappear
DeleteMountPoint.exe "C:\Users\Public\junction"
- [ ] -d added to DeleteMountPoint only for an empty junction directory I created; without -d the reparse point is removed but the directory remains
- [ ] A normal file symlink removed with del and a directory symlink or junction removed with rmdir after its link identity is confirmed, never by recursively deleting its target
- [ ] My proof files, tools and traces removed when no longer needed, original files and ACLs restored, and the privileged service verified healthy
