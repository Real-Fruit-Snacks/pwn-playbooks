# Exam evidence and report

## At the start
- [ ] The current official exam guide and this attempt's control-panel objectives read; the control panel decides each target's required proofs and points
- [ ] One report section per target, in the order I want the machines graded, with initial access and privilege escalation separated
- [ ] Commands, console output, timestamps, target IP addresses and screenshots captured as I work, not reconstructed at the end
- [ ] The current prohibited-tool rules reviewed; no AI chatbot, automatic exploitation, mass vulnerability scanning, spoofing or commercial tool used on the exam
- [ ] Proof contents submitted to the control panel before the exam ends; the report uploaded within 24 hours of the scheduled end, even if I finish early

## Every proof as soon as I capture it
Linux, from an interactive shell, with THE-USER the low-privilege account:
hostname; id; ip addr; cat /home/THE-USER/local.txt
hostname; id; ip addr; cat /root/proof.txt
Windows, from an interactive shell:
hostname & whoami & ipconfig & type C:\Users\THE-USER\Desktop\local.txt
hostname & whoami & ipconfig & type C:\Users\Administrator\Desktop\proof.txt
- [ ] local.txt and proof.txt shown with cat or type from their original locations; a web shell, a copied file or a database read does not count
- [ ] Each screenshot includes the proof contents and the target's IP from ipconfig, ifconfig or ip addr
- [ ] Linux proof comes from root; Windows proof comes from SYSTEM, Administrator or a user with Administrator privileges
- [ ] Only the proof files named by the control panel are expected; a machine may not have both
- [ ] The exact contents submitted to the control panel immediately; the panel does not confirm that a proof is correct

## After each objective
- [ ] A technically competent reader can reproduce the attack from a fresh revert: every command, required file, listener, request and response included
- [ ] The output that proves each claim sits beside it; a screenshot of a shell alone does not explain the exploit
- [ ] An unmodified public exploit is represented by its URL, not pages of copied source
- [ ] A modified exploit includes the original URL, the complete modified code, highlighted changes, why each changed and any shellcode-generation command
- [ ] Failed paths summarized only where they explain a necessary decision; the successful chain stays unambiguous
- [ ] New credentials, hosts and pivots reconciled with :Pb ad or :Pb standalone, and any later proof captured again if access was lost

## Before packaging
- [ ] Every control-panel objective mapped to a report section, proof screenshot and reproduction steps
- [ ] The report converted to PDF and visually reviewed page by page for clipped commands, unreadable text, broken images and incorrect ordering
- [ ] Scripts and PoCs required for reproduction included as text inside the PDF; the archive contains the PDF and no other file format
pdfinfo OSCP-OS-XXXXX-Exam-Report.pdf
pdftotext OSCP-OS-XXXXX-Exam-Report.pdf - | less
- [ ] OS-XXXXX replaced by my exact OSID everywhere; filenames are case-sensitive
- [ ] The submission treated as final: missing evidence cannot be added after upload

## Package, upload and verify
On Kali, with no password on the archive:
7z a OSCP-OS-XXXXX-Exam-Report.7z OSCP-OS-XXXXX-Exam-Report.pdf
7z l OSCP-OS-XXXXX-Exam-Report.7z
stat -c '%n %s bytes' OSCP-OS-XXXXX-Exam-Report.7z
md5sum OSCP-OS-XXXXX-Exam-Report.7z
- [ ] The listing shows exactly the one correctly named report PDF, and the archive is no larger than 200 MB
- [ ] The correctly named archive uploaded to https://upload.offsec.com, preferably from the Kali VM
- [ ] The MD5 shown by the upload page compared with the local md5sum before any final click
- [ ] Submit File clicked after the hashes match, and the acknowledgement email received; spam and junk checked
- [ ] The final PDF, archive and local MD5 retained unchanged until results arrive
