# Cloud & Infra

Back to [`README.md`](../README.md).

## IAM Policy Scoping (JSON Example)

Overbroad runtime policies often sneak in during prototyping. Compare a scoped read policy against a wildcard policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadOnlyOwnAppExports",
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": ["arn:aws:s3:::example-exports-prod/tenant-jobs/*"]
    }
  ]
}
```

Watch for `"Action": "*"` or `"Resource": "*"`, cross-account trust policies lacking `sts:ExternalId` or audience conditions, and low-privilege app workloads sharing a deployment/admin role.

## Storage, Metadata & Egress

- **Object storage:** Confirm buckets block public access by default. Keep presigned download URLs short-lived (minutes, not days) and scoped to one key and one verb (`GET`).
- **Instance metadata:** On cloud VMs, confirm IMDSv2 (session-token-required) or equivalent metadata headers are enforced so unintended HTTP fetches cannot read instance credentials easily.
- **Outbound fetches:** Features that fetch user-supplied URLs (link previews, webhooks, PDF renderers) should enforce scheme allowlists (`https://` only), block loopback/private/metadata IP ranges at connection time (rather than DNS pre-check alone), and disable unsafe redirects.

## GitHub Actions & CI/CD Hygiene

Minimize default workflow token scopes, keep secrets out of untrusted PR triggers, and pin third-party actions to full commit SHAs:

```yaml
permissions:
  contents: read

jobs:
  verify:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@<40-char-commit-sha>
```

Check build logs, container images, and Terraform/IaC state files for accidentally persisted tokens or private keys.
