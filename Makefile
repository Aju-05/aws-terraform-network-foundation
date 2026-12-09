.PHONY: fmt validate init plan clean

fmt:
	terraform fmt -recursive

init:
	terraform init

validate:
	terraform init -backend=false
	terraform validate

plan:
	terraform init
	terraform plan

clean:
	rm -rf .terraform
	rm -f .terraform.lock.hcl
