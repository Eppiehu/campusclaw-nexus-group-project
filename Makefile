.PHONY: check check-security
check:
	bash scripts/quality-gate.sh all
check-security:
	bash scripts/quality-gate.sh security
