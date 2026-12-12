

from scapy.all import rdpcap, IP, TCP
from collections import Counter


# ==================================================
# 1. PROJECT CONFIGURATION
# ==================================================

capture_file = "/home/kali/BWA-Project/wireshark/bwa-target-traffic.pcap"
analyst_ip = "192.168.71.128"
target_ip = "192.168.71.129"


# ==================================================
# 2. LOAD PACKET CAPTURE
# ==================================================

print("\nNETWORK RECONNAISSANCE & TRAFFIC ANALYSIS")
print("=" * 60)

print(f"Analyst IP: {analyst_ip}")
print(f"Target IP: {target_ip}")

try:
    packets = rdpcap(capture_file)

except FileNotFoundError:
    print("\nERROR: Packet capture file not found.")
    raise SystemExit(1)

except Exception as error:
    print(f"\nERROR: Unable to read capture file: {error}")
    raise SystemExit(1)

print(f"Total packets captured: {len(packets)}")


# ==================================================
# 3. TCP PACKET ANALYSIS
# ==================================================

packet_counts = Counter()
port_counts = Counter()
tcp_packet_count = 0

print("\nTCP TRAFFIC DETAILS")
print("-" * 60)

for packet in packets:

    if IP in packet and TCP in packet:

        ip = packet[IP]
        tcp = packet[TCP]

        # Filter traffic involving the target
        if target_ip not in (ip.src, ip.dst):
            continue

        tcp_packet_count += 1
        flags = int(tcp.flags)

        # Classify TCP flags
        if flags & 0x02 and flags & 0x10:
            observation = "TCP SYN/ACK response"

        elif flags & 0x02:
            observation = "TCP SYN request"

        elif flags & 0x04:
            observation = "TCP RST packet"

        elif flags & 0x01:
            observation = "TCP FIN packet"

        elif flags & 0x08 and flags & 0x10:
            observation = "TCP PSH/ACK data packet"

        elif flags & 0x10:
            observation = "TCP ACK-bearing packet"

        else:
            observation = "Other TCP packet"

        packet_counts[observation] += 1
        if ip.dst == target_ip:
            port_counts[tcp.dport] += 1

        elif ip.src == target_ip:
            port_counts[tcp.sport] += 1

        print(
            f"{ip.src}:{tcp.sport} -> "
            f"{ip.dst}:{tcp.dport} | "
            f"Flags={tcp.flags} | "
            f"Observation={observation}"
        )


# ==================================================
# 4. TRAFFIC ANALYSIS SUMMARY
# ==================================================

print("\nTRAFFIC ANALYSIS SUMMARY")
print("=" * 60)

print(f"Total packets captured: {len(packets)}")
print(f"TCP packets involving target: {tcp_packet_count}")

if packet_counts:

    for packet_type, count in packet_counts.most_common():
        print(f"{packet_type}: {count}")

else:
    print("No matching TCP traffic identified.")


# ==================================================
# 5. ASSESSMENT CONCLUSION
# ==================================================
print("\nPORT-LEVEL TRAFFIC ANALYSIS")
print("-" * 60)

if port_counts:
    for port, count in sorted(port_counts.items()):
        print(f"Port {port}: {count} packets")
else:
    print("No port traffic identified.")

print("\nASSESSMENT CONCLUSION")
print("-" * 60)

if port_counts:
    for port, count in sorted(port_counts.items()):
        print(f"Port {port}: {count} packets")
else:
    print("No port traffic identified.")
print("-" * 60)

if tcp_packet_count > 0:

    print("TCP traffic involving the target was identified.")
    print("Packet classification completed successfully.")

else:

    print("No matching TCP traffic was identified.")
    print("Review the packet capture and filtering configuration.")

print("\nEND OF ANALYSIS")
print("=" * 60)

