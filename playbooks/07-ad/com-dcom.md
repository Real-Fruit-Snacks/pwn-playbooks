# COM and DCOM research and activation

- [ ] Use a representative application in a lab; a missing registration or callable method is a candidate, not proof of a usable hijack

## Learn the registration model
- [ ] ProgID is the readable class name; CLSID is the class GUID; IID identifies an interface; AppID groups activation/security settings
- [ ] InprocServer32 points to an in-process DLL; LocalServer32 points to an out-of-process executable and matters for many DCOM paths
- [ ] HKEY_CLASSES_ROOT is a merged view of HKLM and HKCU Software\Classes; per-user registration can take precedence
- [ ] Remote activation also depends on AppID identity, launch/access permissions, authentication and target-side registry resolution

## Discover candidates
Use ProcMon with a narrow process and operation filter, then inspect the observed registration:
Get-ItemProperty 'Registry::HKEY_CLASSES_ROOT\CLSID\{THE-CLSID}\InprocServer32' -ErrorAction SilentlyContinue
Get-CimInstance -ClassName Win32_DCOMApplicationSetting -Filter "AppID='{THE-APPID}'" -ErrorAction SilentlyContinue
- [ ] Start with missing resources, per-user overrides, unusual local servers and components invoked during predictable application startup
- [ ] Inspect LaunchPermission, AccessPermission, Elevation and RunAs values before assuming local or remote activation is allowed
- [ ] Use export review, OLEViewDotNet, DCOMScanner or registry scripting as research aids, not as exploit confirmation

## Build a harmless proxy first
- [ ] Inspect the expected DLL's exports with dumpbin and preserve names, ordinals and behavior needed by the host
- [ ] Forward expected functions to the original DLL and test startup, normal use and shutdown before adding any payload logic
- [ ] Keep DllMain quiet; choose a controlled export or later callback whose timing and return semantics are understood
- [ ] DllCanUnloadNow is not a reliable scheduled trigger and must not have its normal unload semantics broken accidentally

## Compare local hijack with remote DCOM
- [ ] Local: create or alter only the approved per-user class registration, trigger the application, then delete the added keys
- [ ] Remote: instantiate the exact class on the target and inspect available methods and required parameters before attempting execution
- [ ] Well-known Shell/MMC/Office objects are starting examples, not the whole attack surface; custom applications require the same methodology
- [ ] A remote registry/file write can also enable a local COM hijack without native remote DCOM activation

## Clean up and evidence
- [ ] Restore every class/AppID value and original DLL; remove only registrations and artifacts created for the exercise
- [ ] Capture the lookup, registration change, calling process, activation host, method and defensive telemetry
- [ ] Execution via services/WMI instead: :Pb lateral-movement; persistence candidate review: :Pb persistence-research
