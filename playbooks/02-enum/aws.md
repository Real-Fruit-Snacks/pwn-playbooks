# AWS enumeration

## Identity before resources
Credentials from SSRF, source or a file are used through a named profile where possible; metadata retrieval itself is in :Pb ssrf.
export AWS_PAGER=""
export AWS_PROFILE=THE-PROFILE
aws configure list
aws sts get-caller-identity
aws iam get-user
- [ ] Account ID, principal ARN and user or role name recorded before anything else; get-caller-identity also works when many IAM reads are denied
- [ ] Add --region THE-REGION to regional calls, and repeat the resource enumeration in every region in scope
- [ ] AccessDenied saved as evidence of the attempted action, not treated as proof that every related read is denied
- [ ] Read-only enumeration first; no policy attachment, key creation, role assumption or resource change without explicit authorization

## IAM: who the principal is
aws iam get-account-summary
aws iam get-account-authorization-details
aws iam list-users
aws iam list-roles
aws iam list-groups-for-user --user-name THE-USER
aws iam list-attached-user-policies --user-name THE-USER
aws iam list-user-policies --user-name THE-USER
aws iam get-user-policy --user-name THE-USER --policy-name THE-POLICY
- [ ] Group-managed policies followed too: list-attached-group-policies and get-group-policy for every group returned
- [ ] Roles inspected for trust as well as permissions: aws iam get-role --role-name THE-ROLE, then its attached and inline policies
For a managed policy, the default version and then its document:
aws iam get-policy --policy-arn THE-POLICY-ARN
aws iam get-policy-version --policy-arn THE-POLICY-ARN --version-id THE-VERSION
A local simulation of actions I may need, without performing them:
aws iam simulate-principal-policy --policy-source-arn THE-IDENTITY-ARN --action-names iam:ListRoles s3:ListAllMyBuckets s3:GetObject lambda:ListFunctions secretsmanager:GetSecretValue
- [ ] Explicit denies, missing resource ARNs and conditions read in the simulation output; an allowed result is not a reason to run a mutating action
- [ ] Access keys enumerated with list-access-keys and their age with get-access-key-last-used; a second key may explain a different permission set

## S3
aws s3 ls
aws s3 ls s3://THE-BUCKET --recursive --summarize
aws s3api get-public-access-block --bucket THE-BUCKET
aws s3api get-bucket-acl --bucket THE-BUCKET
aws s3api get-bucket-policy --bucket THE-BUCKET
- [ ] Bucket names from web source, certificates and logs tried even when list-buckets is denied; a known name has separate authorization
- [ ] Only a relevant, authorized object downloaded: aws s3 cp s3://THE-BUCKET/THE-KEY ./THE-FILE
- [ ] No upload, delete or public-access change as a probe; object contents, bucket policy and ACL already show the path

## Compute, functions and secrets
aws ec2 describe-instances
aws ec2 describe-security-groups
aws ec2 describe-addresses
aws lambda list-functions
aws lambda get-function --function-name THE-FUNCTION
aws lambda get-function-configuration --function-name THE-FUNCTION
aws secretsmanager list-secrets
aws sns list-topics
aws sns list-subscriptions
aws sns get-topic-attributes --topic-arn THE-TOPIC-ARN
- [ ] Instance user-data, security groups and public addresses mapped to services I can reach; tags often name environments and owners
- [ ] Lambda's get-function response contains a code location; its configuration may expose environment variables, layers and the execution role
- [ ] A secret listed is not automatically a secret I may read; get-secret-value only for an in-scope secret on the attack path
- [ ] SNS topics and subscriptions checked for endpoints and exposed operational messages; no test message published

## Turn reads into a path
- [ ] Principal, policies, role trust, resources and data drawn as separate nodes: what I am, what I may do, what trusts me and where the sensitive data sits
- [ ] A role with a usable trust and a permission I lack on my user: assume-role considered only with authorization, then get-caller-identity repeated so later output belongs to the right identity
- [ ] Cloud credentials found in source or metadata tried from a controlled shell, never pasted into a third-party website
- [ ] Web and API findings fed back into :Pb discovery, :Pb api and :Pb ssrf; leaked passwords reused through :Pb spraying only within scope

## Afterwards
- [ ] JSON responses saved under the target's evidence folder with profile, region, command and time recorded, but secrets redacted from screenshots
- [ ] Environment credentials removed when the work is done
unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN AWS_PROFILE AWS_PAGER
