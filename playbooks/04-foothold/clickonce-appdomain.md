# ClickOnce and AppDomainManager loading

- [ ] Advanced initial-access research in an authorized lab; preserve the original host, configuration and a clean snapshot

## Select a compatible .NET host
- [ ] Confirm the target is a .NET Framework executable with a valid, trusted signature and a normal execution path
- [ ] Inspect the application manifest: requestedPrivileges should be absent or asInvoker, and application manifest identity must be compatible with the technique
- [ ] Check architecture, CLR version, configuration behavior and whether SmartScreen or application control adds prompts
- [ ] Prove the unmodified host starts and runs normally before creating a payload

## Understand the loading contract
- [ ] A custom AppDomainManager assembly derives from AppDomainManager and overrides InitializeNewDomain for controlled initialization
- [ ] The target's .config directs the CLR to the chosen assembly and type through appDomainManagerAssembly and appDomainManagerType
- [ ] Record the assembly's full name, public key/token if present, type name and exact config bytes before publishing
- [ ] Do not assume every .NET executable honors the same configuration; a failed load is a compatibility problem until proven otherwise

## Package the ClickOnce deployment
- [ ] Place the executable, custom assembly and configuration together with no unrelated files
- [ ] Create the application manifest and deployment manifest with the SDK's mage tooling, using the actual entry point and processor architecture
- [ ] Sign artifacts only with a certificate issued for the lab; a copied signature does not make the deployment trusted
- [ ] Host the deployment over the approved channel and test the exact user launch path, including any rundll32 deployment-library variation being evaluated

## Review the whole execution chain
- [ ] ClickOnce creates application-data artifacts under the user's Apps/2.0 hierarchy; capture them before and after installation
- [ ] In-process execution can reduce some remote-process telemetry but does not remove CLR, AMSI, ETW, kernel or behavioral visibility
- [ ] Keep loader and staged-code changes separate so a failing deployment is not mistaken for an EDR detection
- [ ] Record SmartScreen, installation, CLR load, file creation, process and callback evidence

## Clean up and next
- [ ] Remove the ClickOnce application through its normal uninstall path where possible, then remove remaining test artifacts and hosted files
- [ ] Restore any original executable configuration and verify the trusted host still starts
- [ ] Native DLL alternative: :Pb dll-sideloading; in-memory .NET loading contexts: :Pb dotnet-tradecraft
