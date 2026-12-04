# Windows privesc: restricted sessions

## Name the boundary first
whoami /all
$ExecutionContext.SessionState.LanguageMode
Get-PSSessionConfiguration | Select-Object Name, Permission
Get-AppLockerPolicy -Effective | Select-Object -ExpandProperty RuleCollections
- [ ] FullLanguage, ConstrainedLanguage and NoLanguage are different; a missing cmdlet is not by itself proof of JEA
- [ ] A named endpoint with only selected commands: JEA or another constrained runspace
- [ ] Fullscreen Edge, assigned access or an application whitelist: kiosk and application-control work, not proof of JEA
- [ ] The broader host checks, including Defender and AppLocker: :Pb windows-enum

## Reach a named JEA endpoint
From a Windows client, with the endpoint name found in documentation, a script or an error:
$cred = Get-Credential '<Domain>\<Username>'
Invoke-Command -ComputerName <Hostname> -ConfigurationName THE-ENDPOINT -Credential $cred -ScriptBlock { whoami }
Invoke-Command -ComputerName <Hostname> -ConfigurationName THE-ENDPOINT -Credential $cred -ScriptBlock { Get-Command } | Sort-Object CommandType, Name | Format-Table Name, CommandType, Source
- [ ] Enter-PSSession to the default endpoint fails but the named configuration answers: use that exact ConfigurationName, not repeated default-login attempts
- [ ] The remote whoami identity and groups saved: a virtual or delegated account may hold more rights than the connecting user
- [ ] My local $cred and local pipeline are allowed; variables and property access inside the remote ScriptBlock still obey its language mode

## Inventory what the endpoint exposes
Invoke-Command -ComputerName <Hostname> -ConfigurationName THE-ENDPOINT -Credential $cred -ScriptBlock { $ExecutionContext.SessionState.LanguageMode }
Invoke-Command -ComputerName <Hostname> -ConfigurationName THE-ENDPOINT -Credential $cred -ScriptBlock { Get-Command } | Where-Object CommandType -eq 'Function' | Format-List Name, Definition
Invoke-Command -ComputerName <Hostname> -ConfigurationName THE-ENDPOINT -Credential $cred -ScriptBlock { Get-Command THE-COMMAND -Syntax }
- [ ] Every custom function, proxy function, provider, executable and permitted parameter set written down
- [ ] Get-Help THE-COMMAND -Full tried for a command whose syntax is hidden or unclear
- [ ] NoLanguage: only command invocation is available in the remote runspace; variables, arbitrary script logic and direct .NET types there are not an escape
- [ ] RestrictedRemoteServer normally starts with only a small command set; custom functions and role capabilities are the useful review targets

## Use an allowed operation, not a mythical bypass
- [ ] Get-Content or another reader: only files the delegated identity can actually read, with the path and output saved as evidence
- [ ] Set-Content, Add-Content or a deployment function: test a harmless marker in a location I own first, then review privileged scripts and destinations it can reach
- [ ] A permitted executable: its full path and every accepted argument reviewed; an allowed editor, service tool or scripting host may expose a second operation
- [ ] A proxy function with ValidateSet or ValidatePattern: test the actual server-side validation, not just tab completion
- [ ] A custom function runs with the endpoint's delegated rights even when its body uses commands hidden from me; unvalidated path, command or script arguments are the priority
- [ ] Missing ConvertTo-SecureString or another helper: dot-source an available authorized script or use an exposed function; direct ProtectedData calls require a language mode that permits .NET and the same user and host context, :Pb windows-creds
- [ ] No arbitrary operation exposed: stop at the demonstrated boundary and report it instead of claiming a JEA escape

## Kiosk and application-control sessions
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System' | Format-List
Get-ChildItem 'C:\Program Files', 'C:\Program Files (x86)' | Select-Object FullName
- [ ] Assigned access and shell replacement mapped separately from AppLocker or WDAC: an allowed browser is an interface to test, not evidence of a PowerShell runspace
- [ ] In the permitted browser, file:///C:/ and the Downloads folder tried for permitted file browsing and a harmless local proof file
- [ ] Effective AppLocker rules read when the command is available: publisher, hash and path rules are not interchangeable with a name-only rule
- [ ] Only after a rule is understood, a harmless executable copied under an allowed path or name and tested with whoami; renaming alone does not bypass publisher, hash or path validation
- [ ] The intended escape may simply expose cmd.exe or PowerShell as the same kiosk user; privilege escalation still starts again with :Pb windows-enum

## Detection and cleanup
- [ ] JEA command transcripts, PowerShell and WinRM operational logs, process creation and unusual virtual-account activity preserved where authorized
- [ ] My downloaded, renamed, marker and output files listed and removed; no endpoint, role-capability or application-control configuration changed
- [ ] Any file intentionally modified for the authorized test restored from its saved bytes and checked
- [ ] Remote sessions I created closed with Remove-PSSession, and kiosk sessions signed out
