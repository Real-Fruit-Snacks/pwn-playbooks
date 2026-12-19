# CI/CD pipeline and artifact review

- [ ] Authorized repositories, workflows, runners and artifact stores only; changes to source, pipeline or artifacts require exact rollback

## Map the trust chain
- [ ] Source control and branch protection → workflow definition → runner/agent → secrets → artifact repository → deployment
- [ ] Record triggers, job/step definitions, runner isolation, identities, network reachability and artifact promotion rules
- [ ] Jenkinsfile, .gitlab-ci.yml, CircleCI config and .github/workflows are implementation variants of the same trust model
- [ ] Managed ephemeral containers differ sharply from persistent self-hosted shell runners

## Review exposed secrets
- [ ] Inspect relevant repositories, commit history, pipeline variables and artifact content for credentials and internal endpoints
- [ ] Scope scanning to likely teams/projects rather than indiscriminately crawling the entire server
trufflehog filesystem /path/to/authorized-checkout --no-verification
- [ ] Verify candidate secrets only through an approved non-destructive path and redact them from notes
- [ ] UI/log masking commonly performs exact string substitution; it is not access control and transformed output can defeat naive masking

## Pipeline modification review
- [ ] A job or step that prints environment variables can expose deployment, cloud and third-party credentials if the job may access them
- [ ] Poisoned Pipeline Execution turns workflow modification into runner command execution; assess the runner's actual identity and persistence
- [ ] Source changes require understanding initialization/build hooks and avoiding application breakage; do not hide unreviewed changes in production code
- [ ] Preserve the original workflow and prove which actor can trigger the modified definition

## Artifact integrity
- [ ] Evaluate direct artifact overwrite, added libraries/scripts and build steps that alter artifacts before storage
- [ ] Record artifact hashes, signatures, provenance and downstream consumers; a successful build modification can propagate far beyond the runner
- [ ] Native or .NET additions may interact with :Pb dll-sideloading and :Pb clickonce-appdomain

## Clean up and evidence
- [ ] Restore source/workflow files, remove test jobs/runners/artifacts and revoke only credentials created for the exercise
- [ ] Verify branch protection, workflow approval and artifact promotion behave normally after cleanup
- [ ] Capture the change, trigger, runner context, secret exposure, artifact hash and restoration evidence
