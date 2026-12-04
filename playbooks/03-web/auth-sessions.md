# Web authentication and sessions

## Capture the whole lifecycle
- [ ] An account I own, Burp through the whole flow, and the anonymous, login, post-login, logout, password-change and reset requests kept for comparison
- [ ] Authentication guessing stays in :Pb login-forms; this playbook starts once I can observe a valid session of my own
The login page and its cookies, without logging in yet:
curl -sk -c anon.cookies -D anon.headers -o anon.html '<Scheme>://<WebHost>/THE-LOGIN'
grep -i '^Set-Cookie:' anon.headers
- [ ] The response after login compared with the anonymous one: a new session identifier, the same identifier, a JWT or only a client-side role value
- [ ] Cookies, hidden fields, CSRF tokens, redirect targets and any second factor recorded in sequence

## Cookie and session checks
- [ ] Secure, HttpOnly and an appropriate SameSite value on the session cookie; Domain and Path no broader than the application needs
- [ ] A missing, altered, truncated, replayed or expired value tried in Burp Repeater; an unsigned identity or role is not accepted as authentication
- [ ] The session invalidated on the server at logout, password change and privilege change, not merely deleted by the browser
- [ ] The old anonymous session and the old authenticated session both replayed after each event in a clean browser context
- [ ] A JWT's algorithm, signature, claims and expiry tested with :Pb api; decoding it is not validation

## Session fixation
- [ ] A pre-login identifier planted or supplied by the application, then my own account logged in through that same browser state
- [ ] The identifier compared before and after login; if it survives, replay it without credentials in a separate clean browser
- [ ] A session ID accepted from a URL or a cookie I can set for the victim counts as a delivery path; an unrecognised random value alone does not
- [ ] The same check after privilege escalation and password change: rotation only at the first login leaves other transitions exposed

## CSRF on an action that matters
- [ ] Password, email, role, API-key and account-linking changes identified; a harmless preference change is lower value
- [ ] The request replayed with the token removed, empty, from another session, from an earlier response and with a different method or content type
- [ ] A state-changing GET, a form-compatible text/plain POST or a missing Origin and Referer check tried where the framework permits it
For my own test account, with THE-ACTION and THE-BODY copied from the real request:
curl -sk -b test-account.cookies -X POST '<Scheme>://<WebHost>/THE-ACTION' --data 'THE-BODY'
- [ ] The server-side result checked, not just a 200 response; SameSite and CORS are evaluated as separate controls, not assumed to replace a token
- [ ] OAuth login and account linking: state, nonce, redirect_uri and PKCE in :Pb oauth
- [ ] XSS can perform actions as the victim even without reading an HttpOnly cookie: :Pb xss

## Password reset and Host poisoning
Request a reset for an account and mailbox I own, first with each header separately:
curl -sk -X POST '<Scheme>://<WebHost>/THE-RESET' --data 'email=THE-EMAIL' -H 'Host: <LHOST>'
curl -sk -X POST '<Scheme>://<WebHost>/THE-RESET' --data 'email=THE-EMAIL' -H 'X-Forwarded-Host: <LHOST>'
- [ ] The link in my own mail inspected: a poisoned host, a predictable token, token reuse, missing expiry and a reset that fails to invalidate old sessions
- [ ] If the link points at me, the complete flow validated only with a second account I own; no real user's token requested or opened
- [ ] Reset responses, registration and login compared for user enumeration, then rate-limit and lockout checks in :Pb login-forms

## MFA and throttling
- [ ] The post-MFA page requested directly with only the first-factor session; a hidden link is not access control
- [ ] A correct code replayed, an old code tried after a new one, recovery codes reviewed and remember-me cookies compared across browsers
- [ ] Throttles counted per account, IP, session and user agent; distributed or header-based evasion tested only where the authorized lab allows it
- [ ] LOCKED, ERROR and TIMEOUT kept distinct from a bad password; the domain lockout workflow remains :Pb spraying

## Use the result
- [ ] A taken-over session exercised against object IDs and writable roles: :Pb idor and :Pb mass-assignment
- [ ] Credentials, reset links and session material redacted from evidence, while the request sequence and server-side effect remain reproducible
