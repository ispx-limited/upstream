.DEFAULT_GOAL := help
.PHONY: help new index lint

help: ## List the targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-z]+:.*## / {printf "%-8s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

new: ## Start a record: make new FIX=project/short-name
	@test -n "$(FIX)" || { echo "usage: make new FIX=project/short-name" >&2; exit 1; }
	@test ! -e "$(FIX)" || { echo "$(FIX) exists" >&2; exit 1; }
	@mkdir -p "$(FIX)" && cp template/README.md "$(FIX)/README.md" && echo "$(FIX)/README.md"
	@page="$(firstword $(subst /, ,$(FIX)))/README.md"; test -e "$$page" || { cp template/project.md "$$page"; echo "$$page"; }

index: ## Rebuild the indexes
	@python3 scripts/check.py --write

lint: ## Check the records, the links and the indexes
	@python3 scripts/check.py
