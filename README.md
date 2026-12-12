# Network Reconnaissance & Defensive Traffic Analysis Lab

## Project Overview

This project demonstrates an authorised cybersecurity lab assessment using Kali Linux and OWASP Broken Web Applications (BWA). The objective was to perform network reconnaissance, identify exposed services, capture network traffic, and develop a Python-based packet analyser using Scapy.

The project focuses on practical network security monitoring, traffic analysis, service identification, and security reporting.

## Project Objectives

- Perform network reconnaissance using Nmap.
- Identify open TCP ports and exposed services.
- Capture network traffic using Wireshark and tcpdump.
- Examine TCP communication and packet flags.
- Develop a Python script using Scapy to automate packet analysis.
- Generate port-level traffic statistics.
- Document security observations and recommendations.

## Lab Environment

| Component | Details |
|---|---|
| Analyst machine | Kali Linux |
| Target machine | OWASP Broken Web Applications |
| Analyst IP | 192.168.71.128 |
| Target IP | 192.168.71.129 |
| Network interface | eth0 |
| Virtualisation | VMware |

## Tools and Technologies

| Tool | Purpose |
|---|---|
| Nmap | Network reconnaissance and service detection |
| Wireshark | Network packet inspection |
| tcpdump | Network traffic capture |
| Python 3 | Automation and scripting |
| Scapy | Packet parsing and analysis |
| Kali Linux | Security testing environment |
| OWASP BWA | Intentionally vulnerable lab target |

## Project Structure

```text
BWA-Project/
│
├── packet_analyzer.py
├── README.md
├── .gitignore
│
├── scans/
│   ├── bwa-service-scan.xml
│   ├── bwa-service-scan.nmap
│   └── bwa-service-scan.gnmap
│
├── wireshark/
│   ├── bwa-network-analysis.pcapng
│   └── bwa-target-traffic.pcap
│
└── reports/
    └── security-findings.txt
```

## Methodology

### 1. Network Reconnaissance

Nmap was used to identify active services and open TCP ports on the authorised lab target.

Services identified included:

- SSH — Port 22
- HTTP — Port 80
- NetBIOS — Port 139
- IMAP — Port 143
- HTTPS — Port 443
- SMB — Port 445
- Java serialization signature — Port 5001
- Apache Tomcat — Port 8080
- Jetty — Port 8081

### 2. Network Traffic Capture

Wireshark and tcpdump were used to capture and inspect traffic between the Kali analyst machine and OWASP BWA.

The analysis included TCP flags and communication involving the target.

### 3. Python and Scapy Packet Analysis

A custom Python script was developed using Scapy to:

- Read packet capture files.
- Identify IP and TCP packets.
- Filter traffic involving the target.
- Classify TCP flags.
- Count packets by TCP classification.
- Generate port-level traffic statistics.

### 4. Traffic Analysis Results

The captured traffic contained:

| Metric | Result |
|---|---:|
| Total captured packets | 785 |
| TCP packets involving target | 575 |
| ACK-bearing packets | 286 |
| PSH/ACK packets | 113 |
| FIN packets | 61 |
| SYN/ACK packets | 45 |
| SYN requests | 43 |
| RST packets | 27 |

### 5. Port-Level Traffic Results

| Port | Packet count |
|---|---:|
| 22 | 12 |
| 80 | 164 |
| 139 | 21 |
| 443 | 179 |
| 445 | 14 |
| 8080 | 88 |
| 8081 | 97 |

These counts represent packets associated with target service ports in the capture, not unique network connections.

## Security Observations

- Multiple network services were exposed by the target.
- Legacy software versions were identified during service detection.
- HTTP, HTTPS, SSH, SMB and NetBIOS-related services were observed.
- A Java serialization stream signature was identified on port 5001.
- Packet volume alone does not establish exploitation or compromise.

## Security Recommendations

1. Review exposed network services and disable unnecessary services.
2. Upgrade outdated software where supported.
3. Restrict access to administrative services.
4. Review SMB and NetBIOS exposure.
5. Monitor network traffic and system logs.
6. Validate vulnerabilities before assigning risk severity.

## Skills Demonstrated

- Network reconnaissance
- TCP/IP fundamentals
- Port and service identification
- Wireshark packet analysis
- tcpdump traffic capture
- Python scripting
- Scapy packet analysis
- TCP flag classification
- Basic security assessment
- Technical reporting
- Linux command-line operations

## Project Outcome

Successfully completed an authorised network reconnaissance and defensive traffic analysis exercise.

Developed a Python/Scapy packet analyser that automated TCP traffic classification and port-level packet counting.

This project demonstrates practical exposure to network security monitoring and cybersecurity investigation techniques.

## Disclaimer

This project was conducted in an isolated, authorised laboratory environment using OWASP Broken Web Applications.

The target is intentionally vulnerable and was used strictly for educational and defensive cybersecurity learning.

No unauthorised systems were tested.

---

**Author:** Cybersecurity Learner  
**Project:** Network Reconnaissance & Defensive Traffic Analysis Lab
