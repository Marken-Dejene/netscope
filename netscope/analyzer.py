
from collections import Counter
from scapy.all import rdpcap, IP, IPv6, TCP, UDP, DNS, ICMP


def analyze_pcap(file_path: str) -> dict:
    packets = rdpcap(file_path)

    protocols = Counter()
    source_ips = Counter()
    destination_ips = Counter()
    total_bytes = 0

    for packet in packets:
        total_bytes += len(packet)

        if IP in packet:
            source_ips[packet[IP].src] += 1
            destination_ips[packet[IP].dst] += 1

        elif IPv6 in packet:
            source_ips[packet[IPv6].src] += 1
            destination_ips[packet[IPv6].dst] += 1

        if DNS in packet:
            protocols["DNS"] += 1
        elif TCP in packet:
            protocols["TCP"] += 1
        elif UDP in packet:
            protocols["UDP"] += 1
        elif ICMP in packet:
            protocols["ICMP"] += 1
        elif IP in packet or IPv6 in packet:
            protocols["IP_OTHER"] += 1
        else:
            protocols["OTHER"] += 1

    return {
        "total_packets": len(packets),
        "total_bytes": total_bytes,
        "protocols": dict(protocols.most_common()),
        "top_sources": dict(source_ips.most_common(10)),
        "top_destinations": dict(destination_ips.most_common(10)),
    }
