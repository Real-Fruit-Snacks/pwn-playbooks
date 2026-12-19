# Relaying over C2 and Kerberos relay considerations

- [ ] Not on the OSCP exam: relay, coercion and spoofing are kept out as a safe reading; this is for an authorized advanced lab only

## Model the constraints first
- [ ] Record authentication source, listener, target protocol, signing/channel binding, current privileges and the process that owns each required port
- [ ] A Windows implant does not provide the same listener control as an assumed-breach Linux host; LanmanServer normally owns port 445
- [ ] Verify SMB signing, LDAP signing/channel binding, WebClient/WebDAV availability and the intended ADCS or LDAP endpoint independently
- [ ] Decide whether the objective needs a relayed session, SOCKS access, a certificate or a specific write operation before changing services

## Compare C2 relay implementations
- [ ] Stopping or reconfiguring LanmanServer can disrupt file sharing and create obvious service events; it may require reboot
- [ ] Authentication-provider or LSASS hooking risks instability and leaves memory artifacts
- [ ] Packet-redirection drivers introduce driver installation, network and cleanup telemetry
- [ ] Coordinated SMB takeover can avoid some of those changes but requires exact sequencing and restoration of srvnet, srv2 and LanmanServer
- [ ] Keep the implant's SOCKS and reverse-port-forward paths separate from the relay listener's own ports

## Preserve and restore service state
- [ ] Capture service start modes, running state, driver state, existing listeners and normal SMB access before any takeover
- [ ] Use the reviewed smbtakeover implementation for the exact C2/framework and test only in a disposable VM
- [ ] After the relay, stop the relay and forwarded listeners, restore every service/driver to its original state, and verify normal file sharing
- [ ] Do not leave an artificial authentication provider, packet filter, SOCKS listener or port forward behind

## Kerberos relay is not generic NTLM relay
- [ ] Research-specific marshaled target information, SPN construction, name resolution and endpoint authentication determine feasibility
- [ ] Verify any DNS record before adding it and save the original value; the record's consumer and listener must match
- [ ] Signing requirements, SPN/hostname constraints and the certificate endpoint remain explicit prerequisites
- [ ] Standard NTLM listener and target commands are in :Pb ntlm-relay; ADIDNS restoration and reflective relay are there too

## Evidence and next
- [ ] Preserve source authentication, relay target, accepted protocol, resulting identity and all service/network events
- [ ] Remove every DNS record added and restore modified records with the original data value
- [ ] If the result is delegation or certificate enrollment, continue with :Pb delegation or :Pb adcs; otherwise use :Pb lateral-movement
