# AWS Network Foundation with Terraform

A reusable Terraform project that provisions a two-AZ AWS network foundation with public and private subnets, controlled outbound routing, and VPC Flow Logs.

> **Learning / portfolio project:** This repository contains infrastructure code and automated static checks. It does not claim that the infrastructure has been deployed to AWS. Deploy only in an account where you have explicit permission and understand the costs.

## Architecture

```text
                         Internet
                            |
                     Internet Gateway
                            |
              +-------------+-------------+
              |                           |
        Public subnet A             Public subnet B
           (AZ A)                      (AZ B)
              |
         NAT Gateway (optional)
              |
       Private route table
              |
        +-----+-----+
        |           |
   Private A    Private B
   (application)(application)

VPC Flow Logs ---> CloudWatch Logs
```

The module selects two available Availability Zones in the configured region. The sample uses one NAT Gateway to reduce lab cost; private subnet egress therefore depends on the AZ hosting that NAT Gateway.

## Resources created

- VPC with DNS support and DNS hostnames enabled
- Two public and two private subnets across two Availability Zones
- Internet Gateway and public route table
- Optional NAT Gateway, Elastic IP, and private route table
- CloudWatch Log Group for VPC Flow Logs
- IAM role and least-privilege policy for Flow Logs delivery
- Outputs for VPC, subnet, Availability Zone, NAT Gateway, and log group details

## Repository structure

```text
.
├── .github/workflows/terraform.yml
├── main.tf
├── variables.tf
├── outputs.tf
├── versions.tf
├── terraform.tfvars.example
├── Makefile
└── README.md
```

## Prerequisites

- Terraform >= 1.6
- AWS CLI and credentials for a sandbox account
- IAM permissions to create VPC, subnet, route, Elastic IP, NAT Gateway, IAM, and CloudWatch Logs resources

## Quick start

```bash
git clone https://github.com/Aju-05/aws-terraform-network-foundation.git
cd aws-terraform-network-foundation

cp terraform.tfvars.example terraform.tfvars
# Edit terraform.tfvars for your sandbox.

terraform fmt -recursive
terraform init
terraform validate
terraform plan
```

Review the complete plan before applying:

```bash
terraform apply
```

To avoid NAT Gateway charges during a basic validation exercise, set:

```hcl
enable_nat_gateway = false
```

This disables the NAT Gateway and private default route. Private subnets will not have internet egress through this project.

## CI checks

GitHub Actions runs on pushes to `main`, pull requests, and manual dispatch. It performs:

1. Terraform formatting check
2. Backend-free initialization
3. Terraform configuration validation
4. Checkov static security / misconfiguration scan (soft-fail so findings are visible without blocking learning workflows)

The workflow does **not** authenticate to AWS, create infrastructure, or run `terraform apply`.

## Cost and production considerations

- NAT Gateway has hourly and data-processing charges; an Elastic IP may also incur charges depending on AWS billing rules.
- CloudWatch Logs ingestion and retention incur charges.
- A single NAT Gateway is a cost-saving lab pattern, not a multi-AZ highly available egress design.
- For production, evaluate one NAT Gateway per AZ, route each private subnet through its local NAT, add endpoint services where appropriate, and review resilience, security, logging, and cost requirements.
- Set a deliberate Flow Logs retention period and review the IAM permissions before deployment.

## Cleanup

If you deployed the stack, inspect the target account and Terraform workspace, then run:

```bash
terraform plan -destroy
terraform destroy
```

Confirm the destroy plan before approving it. Do not delete resources that are shared with other workloads.

## Validation status

The repository includes Terraform configuration and CI validation definitions. A successful AWS deployment, live traffic test, or production readiness assessment is not claimed; perform and document those checks in your own authorized sandbox before describing them as completed.
