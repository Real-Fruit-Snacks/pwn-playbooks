# Advanced .NET tradecraft

- [ ] Use a development VM and representative endpoint telemetry; managed code is easy to inspect, so test both execution and reverse-engineering outcomes

## Separate language, runtime and loading model
- [ ] C# compiles to IL; .NET supplies CLR, JIT, libraries and runtime integration
- [ ] .NET Framework AppDomains and modern AssemblyLoadContext are different loading models; a collectible context is required for unload behavior
- [ ] Managed assemblies can often be decompiled with dnSpy or ILSpy, making source review and build provenance part of the workflow
dotnet build -c Release
- [ ] Compare managed, in-memory and AOT output by compatibility and observed telemetry, not file format alone

## P/Invoke and D/Invoke
- [ ] Traditional P/Invoke uses normal module/import resolution; D/Invoke can resolve exports, manually map modules and assist syscalls
- [ ] Resolving the same export from an already loaded module can produce the same function address whether reached through IAT or EAT
- [ ] Manual mapping changes module layout, not the called function's behavior or kernel visibility
- [ ] Review dynamic-resolution code, private memory and error handling alongside the API call itself

## In-memory execution and Donut
- [ ] Donut can turn supported assemblies into position-independent shellcode using unmanaged CLR hosting
- [ ] Staging, delayed imports and custom loading contexts provide flexibility but do not remove CLR, metadata, memory or behavioral telemetry
- [ ] Test shellcode architecture, framework version, entry-point arguments and host stability before integrating it into a loader

## Obfuscation as a build discipline
- [ ] Renaming and control-flow transformations raise analysis cost; they do not establish trust or prevent behavioral analysis
- [ ] Check obfuscator support for the exact target framework; older Confuser variants may not support current .NET
- [ ] Compare input/output in a decompiler and run the complete test suite after every protection change
- [ ] Keep private symbols, source mapping, protected-build settings and deployed SHA-256 in the build record
- [ ] Automate repeatable obfuscation in CI rather than manually changing settings per release

## Loading contexts and cleanup
- [ ] Custom AppDomain/AssemblyLoadContext use is documented functionality, not guaranteed monitoring blindness
- [ ] Unload contexts where supported, release streams/handles and remove test assemblies and generated shellcode
- [ ] Native loader alternative: :Pb process-injection; ClickOnce/AppDomainManager path: :Pb clickonce-appdomain
