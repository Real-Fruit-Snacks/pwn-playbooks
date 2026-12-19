# PKINIT, Pass-the-Cert and certificate identity

- [ ] Certificate and domain-controller changes only within an authorized lab; preserve original key credentials, templates and account attributes

## Validate the certificate and KDC path
- [ ] The certificate must be valid, chain to a trusted CA, have suitable key usage and be accepted for NT authentication
- [ ] PKINIT changes Kerberos preauthentication to public-key cryptography; later service-ticket use follows normal Kerberos behavior
- [ ] Confirm the DC supports PKINIT before relying on it; KDC_ERR_PADATA_TYPE_NOSUPP is a capability error, not a password error
- [ ] Keep FQDN, realm and clock correct: sudo ntpdate <DCIP>

## Use the certificate
At the pwn-broker prompt: tool install certipy.
certipy auth -pfx 'THE-IDENTITY.pfx' -dc-ip <DCIP>
- [ ] certipy auth returns a TGT and can recover the account's NT hash through the PKINIT exchange; protect both as account credentials
- [ ] Password reset alone may not address added key credentials or issued certificates; response must cover both trust paths
- [ ] Protocol details such as offered encryption types can fingerprint common tooling; compare native Windows and Impacket-based flows rather than claiming one is invisible

## When PKINIT is unsupported
- [ ] Schannel authentication to LDAP may provide a certificate-based alternative when supported by the domain
- [ ] PassTheCert or certipy's LDAP shell path can enable directory operations without making unsupported PKINIT work
certipy auth -pfx 'THE-IDENTITY.pfx' -dc-ip <DCIP> -ldap-shell
- [ ] Schannel and PKINIT are different protocols with different logs and prerequisites; do not treat them as interchangeable evidence

## Manual PKINITtools review
Use a dedicated environment and the certificate's actual PFX password:
python3 gettgtpkinit.py -cert-pfx 'THE-IDENTITY.pfx' -pfx-pass 'THE-PFX-PASSWORD' -dc-ip <DCIP> '<Domain>/THE-IDENTITY' identity.ccache
export KRB5CCNAME=identity.ccache
python3 getnthash.py -key 'THE-ASREP-KEY' -dc-ip <DCIP> '<Domain>/THE-IDENTITY'
- [ ] Save the AS-REP key only for the authorized test and remove the ccache and key material afterward
- [ ] Shadow-credential setup and removal are in :Pb shadow-credentials; template attacks and ESC mapping are in :Pb adcs and :Pb adcs-esc

## Clean up and evidence
- [ ] Restore any template or msDS-KeyCredentialLink change and remove only credentials/artifacts added for the test
- [ ] Record certificate chain, EKU, KDC capability, authentication protocol, resulting identity and issued artifacts
- [ ] Unset KRB5CCNAME and securely handle the PFX, private key, TGT and recovered NT hash
