# HTML and WebAssembly delivery

- [ ] Use only an authorized test page and payload; keep the payload hash, hosting lifetime and cleanup owner recorded

## Baseline: ordinary HTML smuggling
- [ ] A page assembles bytes in browser memory, creates a Blob/object URL and invokes the browser download behavior
- [ ] Test a direct download and the smuggled path separately so network filtering and browser behavior are not conflated
- [ ] Verify the downloaded file's SHA-256 matches the source; a successful click with a corrupted file is a failed test
- [ ] Prefer an intentional user action over automatic download when the lab objective includes realistic interaction

## Assume scanners render the page first
- [ ] Mail gateways, Safe Links, proxies and sandboxes may fetch and execute JavaScript before a user arrives
- [ ] Review obvious Blob, object-URL, base64-decoding and scripted-download signatures, but do not treat renaming as a complete defense
- [ ] Browser/WebDriver, plug-in, language, screen and timing checks can filter some automation; they are not proof of a human
- [ ] Give automated and unauthorized clients a controlled decoy without exposing the payload or backend details

## Move implementation into WebAssembly
- [ ] Compile the smallest C++ component necessary with Emscripten and keep JavaScript glue limited to loading and invoking it
- [ ] Decide whether payload data is embedded or staged at runtime; protect the staging endpoint and record its lifetime
- [ ] Keep browser compatibility, DWARF debugging symbols and production builds separate so debug artifacts do not ship accidentally
- [ ] WebAssembly changes the code shape and analysis cost; it does not make browser downloads invisible

Example build shape, adapted to the reviewed project:
source /path/to/emsdk/emsdk_env.sh
cmake -S . -B build
cmake --build build --config Release
- [ ] Export only the required function and use generic project/function names that do not disclose intent
- [ ] Test the page in the intended browser and with scanner-like automation; note any feature or headless checks that misfire

## Landing-page protection and hosting
- [ ] A challenge such as Cloudflare Turnstile can reduce automated retrieval but adds provider, privacy and compatibility dependencies
- [ ] Third-party object storage can benefit from normal enterprise use, but provider reputation alone is not a bypass
- [ ] Disable public directory listing and unnecessary logs; restrict direct backend access and serve a deliberate decoy

## Clean up and next
- [ ] Remove hosted modules, staged data, payloads and test downloads; invalidate any cached object after removal
- [ ] Verify no public source map, debug symbol, source repository or build log exposes the payload
- [ ] Infrastructure and redirector checks: :Pb red-team-infrastructure; trigger and carrier: :Pb phishing-operations
