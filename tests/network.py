"""Validate IPv4 inventory geometry without opening sockets."""
from ipaddress import ip_address, ip_network
from itertools import combinations
import json
import sys


def validate(data):
    lan, pods, services = networks = [ip_network(v) for v in data["networks"]]
    nodes = [ip_address(v) for v in data["nodes"]]
    if not all(n.version == 4 for n in networks):
        raise ValueError("Only IPv4 is supported")
    if any(a.overlaps(b) for a, b in combinations(networks, 2)):
        raise ValueError("Overlapping networks")
    if len(nodes) != len(set(nodes)) or any(
        n not in lan or n in (lan.network_address, lan.broadcast_address) for n in nodes
    ):
        raise ValueError("Node address collision or invalid LAN membership")
    if pods.num_addresses < 64 * len(nodes) or services.prefixlen > 24:
        raise ValueError("Insufficient pod blocks or service space")
    if data["live"]:
        reserved = ["192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24"]
        if any(n.overlaps(ip_network(r)) for n in networks for r in reserved):
            raise ValueError("Replace documentation ranges before connecting")


if __name__ == "__main__":
    validate(json.load(sys.stdin))
