# Deployment runbook

## Prepare a site outside the repository

1. Review [dependencies](dependencies.md). Use a dedicated controller environment, a trusted SSH configuration and verified host keys. Confirm out-of-band access and a recovery plan for every target.
2. From the repository root, copy the examples into a new restricted directory outside any Git work tree.

   ```bash
   umask 077
   site=$(mktemp -d "$HOME/k8s-site.XXXXXXXX")
   cp examples/cluster.yml examples/site.yml "$site/"
   export ANSIBLE_ROLES_PATH="$PWD/roles"
   ```

3. Set stable hostnames matching the inventory aliases and ensure name resolution works on every node. Set one control-plane and at least one worker address. Set the LAN subnet, control-plane address, interface name, and nonoverlapping pod and service networks. The chosen interface must exist on each target. Ensure enough pod blocks for growth.
4. Review all package versions and repository signing keys. Replace all four checksum placeholders with independently verified SHA-256 values for the exact files referenced in the roles. Use trusted upstream release material and check key fingerprints before accepting a new digest. Never bypass verification to get past a changed artifact.
5. Keep SSH identities, privilege escalation and application credentials external. Confirm remote sudo access. Use the Ansible prompt option if interactive escalation is required.

## Preflight and execution

Run from the checkout root with the virtual environment active. The examples use Bash arrays.

```bash
target=(-i "$site/cluster.yml" -e "@$site/site.yml")
ansible-playbook "${target[@]}" playbooks/preflight.yml
```

When the target list and recovery options have been reviewed, set `site_enabled: true` in the external variables file. Repeat preflight to exercise the enabled-site checks. Confirm the intended hostnames and availability of all pins, then run on the isolated lab only:

```bash
ansible-playbook "${target[@]}" playbooks/preflight.yml
ansible-playbook "${target[@]}" playbooks/deploy.yml
ansible-playbook "${target[@]}" playbooks/validate.yml
```

The authorization play creates temporary target groups only after local validation. Do not predefine the approved groups, skip safety tasks, pass a host limit or target an existing cluster for initialization. The deployment is not a dry run. Use the offline tests for rehearsal.

## Optional chart contract

Preinstall Helm 3 on the control plane if using add-ons. Stage a verified chart archive and reviewed values file on that host. Replace the empty chart mapping with release lists under the layer keys described in [the framework](framework.md). For example:

```yaml
platform_charts:
  traefik:
    - name: traefik
      namespace: ingress
      archive: /opt/site/charts/traefik.tgz
      sha256: REPLACE_WITH_VERIFIED_CHART_DIGEST
      settings: /opt/site/values/ingress.yml
```

Each archive is checked before Helm runs. Values should refer to separately provisioned sensitive resources. The operator remains responsible for CRDs, address pools, storage classes, issuer setup and application-specific prerequisites.

## Routine operation

After a successful baseline, run `ansible-playbook "${target[@]}" playbooks/maintain.yml` during an approved maintenance window. Review changed permissions and update availability before scheduling any package changes. This command neither upgrades Kubernetes nor performs a reboot. Stop on unexpected results and preserve diagnostics privately.
