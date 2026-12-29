# The 18-phase framework

The reference workflow has eleven provisioning plays and a separate validation play. The public version combines those into one deployment and adds six numbered maintenance stages. Run maintenance independently after reviewing a healthy baseline. A phase number indicates order, not an instruction to run every play on every change.

| Phase | Implementation | Evidence or handoff |
|---:|---|---|
| 01 | common | Confirm OS, CPU and interface. Install prerequisites, handle swap, load bridge modules and set forwarding. |
| 02 | crio | Verify repository key checksum, configure systemd cgroups, disable the default bridge when present and check runtime version and socket. |
| 03 | kubernetes | Install pinned kubeadm, kubelet, kubectl and CRI tools. Verify versions and configure holds. |
| 04 | control_plane | Render kubeadm v1beta4 and initialize once. Wait for the API readiness endpoint. |
| 05 | workers | Join workers serially with short-lived, log-suppressed bootstrap material. Check registration and label the nodes. |
| 06 | calico | Verify the operator artifacts, apply the VXLAN configuration and wait for networking and CoreDNS. |
| 07 | addons · metallb | Optional Helm releases. Review address ownership and layer 2 policy separately. |
| 08 | addons · traefik | Optional ingress controller. Review service exposure before providing values. |
| 09 | addons · cert_manager | Optional certificate controller. The operator supplies issuer and trust policy. |
| 10 | addons · rancher | Optional management plane. Validate chart and API compatibility first. |
| 11 | addons · monitoring | Optional ordered releases for metrics, logs and dashboards. Supply storage and retention settings externally. |
| 12 | validation | Check the API, every expected node and both core rollouts. Also available through validate.yml. |
| 13 | maintain | Read service facts and require active CRI-O and kubelet services. |
| 14 | hardening | Check ownership and type before restricting the kubelet configuration to its owner. Recheck the service. |
| 15 | maintenance | Refresh package metadata, then run the conservative upgrade task in check mode. |
| 16 | maintain | Compare the expected critical package list with actual holds. |
| 17 | maintain | Read the OS reboot marker without restarting nodes. |
| 18 | validation | Repeat the cluster checks after maintenance. |

## Failure handling

Ansible stops the workflow on fatal errors. That does not revert completed changes. A failed bootstrap can leave configuration files behind. Inspect those files and node state before retrying. The admin configuration and worker kubelet configuration are initialization guards, not proof that the cluster is healthy.

Helm uses an atomic release operation. This covers that release only. Repeated upgrades can create new revisions, and a rollback does not guarantee restoration of stored application data. The final checks cover core platform readiness. Verify optional services individually, including ingress, TLS and application functionality.
