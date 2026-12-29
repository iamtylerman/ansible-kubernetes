# Security boundaries

Report security concerns privately to the maintainer. Do not post real inventories, command output, deployment logs, credentials or live target addresses in issues. Use minimal examples with documentation-only network ranges.

The examples cannot authorize remote runs. Treat inventories and variable files as trusted code. Keep host verification enabled. Use dedicated privilege escalation and short-lived bootstrap credentials. The worker join tasks suppress output. Keep controller logs restricted and avoid verbose logging when handling sensitive inputs.

Never commit rendered configuration, backups, kubeconfigs, keys, package caches or operational reports. A restrictive ignore file is included as a convenience. Review the actual index and scan the complete Git history before publishing.
