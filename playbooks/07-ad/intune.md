# Intune managed-endpoint operations

- [ ] Authorized tenant and devices only: Intune is a privileged control plane, and every script or assignment change needs an owner and rollback plan

## Establish control and scope
- [ ] Identify Global/Intune administrators, scoped roles, device filters, assignments and existing change history
- [ ] Distinguish Entra device records from Intune-managed devices and confirm the intended target is actually managed
- [ ] Review platform, remediation, compliance and application scripts for credentials, privileged content and unexpected assignments
- [ ] Capture current scripts, assignments, scope tags and normal sync behavior before changing anything

## Compare execution mechanisms
- [ ] Platform scripts provide administrative deployment with configurable user/SYSTEM context and retry behavior
- [ ] Remediation scripts support scheduled or on-demand health/remediation workflows and can create periodic execution
- [ ] Application and script packages have their own detection, install, retry and logging semantics
- [ ] Execution frequency, changed-script behavior and sync timing are implementation details to verify, not assumptions

## Controlled deployment checklist
- [ ] Use a harmless proof that writes only a labeled test result and does not weaken device security
- [ ] Limit assignment to the smallest approved device group and preserve every original assignment before adding a test
- [ ] Confirm script content hash, execution context, target group, retry count and expected output location
- [ ] Watch Intune deployment status, device sync, script output, Microsoft Graph and endpoint process events together

## Credential and persistence review
- [ ] Search platform/remediation/compliance scripts and packages for embedded credentials or reusable administrative material
- [ ] Treat script content read access and deployment permission as separate privileges
- [ ] A script can become persistence through repeated execution; document its schedule and all devices in scope before testing that behavior

## Restore and report
- [ ] Remove only the test script, package and assignment created for the exercise; restore every original group/filter/scope tag
- [ ] Force a sync only within the approved plan and verify the test artifact is gone from the device
- [ ] Record administrator identity, Graph changes, assignment, execution result and cleanup
- [ ] Identity and token foundations: :Pb entra-id
- [ ] Not on the OSCP exam: on-premises client-push relay and coercion stay in :Pb sccm-advanced
