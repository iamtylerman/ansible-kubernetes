# Compatibility and provenance

| Component | Target and limits |
|---|---|
| Controller | Linux, Bash and Python 3.12. Offline checks used ansible-core 2.21.7 and ansible-lint 26.11.1. Built-in modules only. |
| Bare metal | Reference hardware is Raspberry Pi 5 with 16 GB RAM and local NVMe. Target architecture is aarch64. No x86 target validation is claimed. |
| Host OS | Ubuntu Server 26.04, systemd, Python 3, APT, SSH and sudo. Install the OS and configure Ethernet, DNS, time synchronization and stable addresses before using Ansible. |
| Runtime | CRI-O and Kubernetes on matching minor tracks. The example pins the 1.36 family and uses systemd cgroups. Supply a kernel with overlay and bridge netfilter support. Disable swap generators that can reactivate swap after reboot. |
| Networking | IPv4, distinct LAN, pod and service CIDRs, direct node connectivity and Calico VXLAN. Review firewall policy for the selected versions. Supply working outbound repository and registry access. |
| Optional platform | Helm 3 in the privileged PATH on the control plane, ARM64-compatible images, local charts and external settings. No charts are bundled. |

The example pins reflect a reference environment. Confirm package availability, image support and compatibility for your site. The public extraction has undergone static checks and offline template rendering only.

## Sources to review

- [Ansible](https://docs.ansible.com/ansible/latest/) and [Ansible lint](https://ansible.readthedocs.io/projects/lint/)
- [Kubeadm prerequisites](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/) and [cluster creation](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/)
- [CRI-O packaging](https://github.com/cri-o/packaging) and [Calico operator installation](https://docs.tigera.io/calico/latest/getting-started/kubernetes/quickstart)
- [Helm](https://helm.sh/), [MetalLB](https://metallb.io/), [Traefik](https://doc.traefik.io/traefik/), [cert-manager](https://cert-manager.io/) and [Rancher](https://ranchermanager.docs.rancher.com/)

The key URLs are in the CRI-O and Kubernetes tasks. Calico uses the project CRD and operator manifests from the selected release tag. Verify all four artifacts independently before populating the site checksums. Review upstream licensing and retain the applicable notices if redistributing any dependencies.
