# Resilient red team infrastructure

- [ ] Authorized lab or engagement only: the owner, scope, data locations, lifetime and teardown contact are recorded before any cloud resource is created

## Threat-model the whole chain
- [ ] Diagram operator access, teamserver management, C2 listener, redirectors, domains, certificates, payload host, mail delivery and logging
- [ ] For each component record what is public, what it reveals, whether it holds client data, and what else is exposed if it is attributed
- [ ] Separate scenarios: one burned domain, redirector or listener must not contaminate another
- [ ] Give every asset an owner, purpose, creation date, expiry and exact teardown procedure

## Design for recovery, not complexity
- [ ] Keep management interfaces private; put only the redirector or intended landing service on the internet
- [ ] Separate the security layer, obfuscation layer and private C2 layer
- [ ] Prefer a small design that another operator can rebuild over a chain of providers nobody can maintain
- [ ] Remove framework-default headers, certificates and management fingerprints before exposing a service
- [ ] Return a deliberate decoy for unauthorized requests without revealing the real backend

## Choose a redirector by behavior
- [ ] Cloudflare Workers or AWS Lambda: programmable request validation and serverless lifetime; protect the origin and environment variables
- [ ] CloudFront or Azure Front Door: managed edge and rules; dynamic C2 caching disabled
- [ ] Azure App Service or a VPS: full rewrite/proxy control; harden configuration and public error responses
- [ ] Provider reputation is not a defense: model expected enterprise traffic and assess whether the choice stands out in the target

## Origin and request checks
- [ ] Restrict the origin to expected redirector networks where practical, and validate a shared header or equivalent signal
- [ ] Match only the intended method, path, user agent and headers; do not turn the filter into a fingerprint of the operation
- [ ] If callbacks look random, check CDN caching before blaming the implant: cached responses can suppress check-ins until invalidation
- [ ] Verify direct origin access is denied and that no debug response names the real listener

## Domains and campaign isolation
- [ ] Separate sending, landing and callback domains; track registrar, DNS, certificate, category and blocklist state
- [ ] Review certificate-transparency exposure before naming hosts; avoid unnecessary target-brand typosquatting
- [ ] Give payload and phishing pages bot/scanner handling that has been tested against both a real client and a scanner-like client
- [ ] Keep engagement data out of redirector logs, URLs and decoy content

## Automate with Terraform and Ansible
Use Terraform for provisioning and Ansible for configuration. Keep both in a reviewed project directory, with secrets in the approved secret store rather than HCL, inventory or profiles.
terraform init
terraform fmt -check
terraform validate
terraform plan -out=tfplan
terraform apply tfplan
terraform output -json > outputs.json
ansible-playbook -i inventory.ini site.yml --check --diff
- [ ] Generate the Ansible inventory and C2 profile from structured output rather than copying values by hand
- [ ] Restrict security groups to the operator and required redirector paths; never open C2 management to 0.0.0.0/0
- [ ] Verify host-rotation semantics in the actual framework: some rotate only after the current host fails, not on every request

## Prove and destroy
- [ ] Test the intended callback, unauthorized request, direct-origin request, redirector failure and rebuild from scratch
- [ ] Capture provider, DNS, endpoint and C2 logs so the infrastructure's own attack surface is reviewed
- [ ] Save required evidence, then run terraform destroy and verify every named resource is gone
- [ ] Payload and listener details: :Pb havoc and :Pb sliver; delivery continues in :Pb html-wasm-smuggling and :Pb phishing-operations
