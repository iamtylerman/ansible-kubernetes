#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export ANSIBLE_ROLES_PATH="$PWD/roles"
export PYTHONDONTWRITEBYTECODE=1
fixture=(-i examples/cluster.yml -e @examples/site.yml)
python3 -m unittest discover -s tests
for play in playbooks/*.yml tests/render.yml; do
    ansible-playbook "${fixture[@]}" --syntax-check "$play"
done
ansible-playbook "${fixture[@]}" playbooks/preflight.yml
ansible-playbook "${fixture[@]}" tests/render.yml
# Only the local gate is invoked. No remote plays are in this file.
if result=$(ansible-playbook "${fixture[@]}" playbooks/authorize.yml 2>&1); then
    echo 'The example unexpectedly passed the deployment gate.' >&2
    exit 1
fi
grep -q 'Remote runs require a complete site' <<< "$result"
ansible-lint --offline --strict playbooks/*.yml tests/*.yml roles/*/{tasks,handlers}/*.yml examples/*.yml
