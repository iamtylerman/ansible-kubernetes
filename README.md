# ansible-kubernetes

Provision a single-control-plane Kubernetes cluster on Ubuntu ARM64 hosts with Ansible, CRI-O, kubeadm and Calico. The workflow starts with an installed operating system and SSH access. It ends with API, node, DNS and network checks. A separate maintenance playbook checks package holds and simulates updates without installing them.

This is the reusable automation companion to [homelab](https://github.com/iamtylerman/homelab). The reference environment uses three Raspberry Pi 5 boards. This public edition has been tested offline. It has not been deployed against the operational cluster.

## Start without a cluster

Use a Linux controller with Python 3.12, Git, Bash and virtual environment support. From the repository root, create a dedicated environment outside the checkout.

```bash
python3.12 -m venv "$HOME/.venvs/ansible-kubernetes"
source "$HOME/.venvs/ansible-kubernetes/bin/activate"
python -m pip install ansible-core==2.21.7 ansible-lint==26.11.1
export ANSIBLE_ROLES_PATH="$PWD/roles"
bash tests/check.sh
```

The checks use local fixtures, parse all playbooks, render both templates, reject an unsafe deployment, and run strict lint. To review the inventory alone, run:

```bash
ansible-playbook -i examples/cluster.yml -e @examples/site.yml playbooks/preflight.yml
```

The example contains documentation-only addresses, disabled deployment and checksum placeholders. No credentials are needed for offline tests.

## Entry points

| File | Purpose | Effects |
|---|---|---|
| [preflight.yml](playbooks/preflight.yml) | Check host groups, network geometry and package inputs | Controller only |
| [deploy.yml](playbooks/deploy.yml) | Prepare hosts, bootstrap Kubernetes, join workers and apply optional charts | Changes target hosts |
| [validate.yml](playbooks/validate.yml) | Check API readiness, expected nodes, Calico and CoreDNS | Reads cluster status |
| [maintain.yml](playbooks/maintain.yml) | Apply kubelet file permissions, refresh package metadata, simulate upgrades and verify health | Changes permissions and APT metadata |

See the [18-phase framework](docs/framework.md) for how these plays fit together. The first twelve phases follow the reference deployment and validation order. Phases 13–18 organize follow-up work for this public edition.

## Deployment boundaries

Read the [installation and deployment guide](docs/deployment.md) before enabling a site. Use fresh, disposable targets for the first run. Provisioning can disable swap, update boot configuration, install held packages, change networking and restart services. There is no reset path or automated control-plane upgrade here.

Optional Helm phases consume operator-reviewed, local chart archives and settings. With the default empty chart map they do nothing. The core installation does not create an ingress endpoint, issue certificates or deploy a monitoring stack automatically.

## Maintenance and contributions

For the read-only Linux audit and vulnerability verification tools that complement these roles, see [devsecops-lab](https://github.com/iamtylerman/devsecops-lab).

- [Hardware, software and upstream dependencies](docs/dependencies.md)
- [Public and private change workflow](docs/synchronization.md)
- [Security boundaries](SECURITY.md)
- [MIT license](LICENSE) and [attribution](NOTICE)
