# Security policy

## Reporting

Do not publish credentials, access keys, account identifiers, private network details, or other sensitive information in issues.

For a suspected security issue, contact the repository owner privately through GitHub rather than opening a public issue.

## Safe usage

- Use a dedicated sandbox AWS account.
- Prefer short-lived credentials and least-privilege IAM permissions.
- Never commit `terraform.tfvars`, state files, plan files, or credentials.
- Review Terraform plans before applying changes.
- This project does not deploy resources from GitHub Actions.
