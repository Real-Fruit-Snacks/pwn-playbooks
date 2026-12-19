# Phishing operations and delivery workflows

- [ ] Explicit authorization for recipients, pretext, sending domains, metrics and payload; no uninvolved third parties or real credential capture outside the approved platform

## Separate pretext from deliverability
- [ ] Pretext: role, timing, expected workflow and requested action are believable without unnecessary personal data
- [ ] Delivery: sender reputation, DNS, domain category, TLS, blocklists and gateway behavior are tested before the campaign
- [ ] Test with a controlled mailbox and the actual link/attachment type; a convincing email that never arrives is not a viable chain
- [ ] Measure only approved events and retain the minimum evidence needed

## Domain and mail hygiene
- [ ] Track domain ownership, age, registrar, MX, SPF, DKIM, DMARC, category and blocklist state throughout the operation
- [ ] Separate sending and landing assets and keep campaign scenarios isolated
- [ ] Understand each control: SPF authorizes sending hosts, DKIM signs mail, DMARC aligns and sets policy; none proves message intent
- [ ] Use mail-tester or an approved test mailbox to inspect headers, authentication and spam placement before sending

## Direct Send review
- [ ] Direct Send is a tenant-specific SMTP path for devices and applications, not a generic authenticated open relay
- [ ] Resolve the target's MX and confirm the exact endpoint and port rather than guessing a hostname
dig MX <Domain> +short
- [ ] Test only a controlled recipient and inspect tenant connector, spam and authentication behavior; current Microsoft controls may change the result
- [ ] If outbound TCP/25 is blocked from the lab, document it and use the approved relay rather than an unrelated third-party proxy

## Payload-less execution paths
- [ ] Quick Assist and similar remote-help workflows require explicit user participation; evaluate the consent prompt and process/network telemetry
- [ ] ClickFix-style pretexts persuade a user to paste and run content; evaluate the Run-dialog, command-line and child-process evidence rather than attachment controls
- [ ] Device-code and remote-assistance paths shift the event from a malicious file to identity, consent and user behavior

## Landing and payload coordination
- [ ] Use a benign decoy for scanners and unauthorized visitors, and test the intended browser path separately
- [ ] Keep payload hosting, sending and callback infrastructure isolated and time-limited
- [ ] Browser-assembled delivery: :Pb html-wasm-smuggling; payload carrier and sideloading: :Pb dll-sideloading, :Pb clickonce-appdomain

## Clean up and report
- [ ] Stop the campaign and listeners, retire or mark every used domain, and remove hosted payloads and collected test data
- [ ] Record delivered/failed messages, user-action evidence, mail headers, detections and the exact restoration of any modified mailbox or connector
- [ ] Traditional Office carriers remain in :Pb phishing-payloads; infrastructure lifecycle is in :Pb red-team-infrastructure
