# Network Reconnaissance & Defensive Traffic Analysis Lab

**Project Type:** Practical Cybersecurity / Blue Team Lab  
**Environment:** Kali Linux + OWASP Broken Web Applications  
**Tools:** Nmap, Wireshark, tcpdump, Python and Scapy  
**Author:** Cybersecurity Learner

---

## 1. Project Overview

This project demonstrates an authorised network reconnaissance and defensive traffic analysis exercise conducted in a controlled OWASP Broken Web Applications (BWA) laboratory environment.

The objective was to identify exposed network services, capture and inspect network traffic, analyse TCP communication, and develop a custom Python-based packet analyser using Scapy.

The project demonstrates practical skills in network reconnaissance, packet inspection, traffic classification, automation and security reporting.

## 2. Project Objectives

- Perform network reconnaissance using Nmap.
- Identify open TCP ports and exposed services.
- Capture network traffic using Wireshark and tcpdump.
- Analyse TCP communication and packet flags.
- Develop a Python script using Scapy to automate packet analysis.
- Generate port-level traffic statistics.
- Identify potential security concerns.
- Document findings and defensive recommendations.

## 3. Lab Environment

| Component | Details |
|---|---|
| Analyst machine | Kali Linux |
| Target machine | OWASP Broken Web Applications |
| Analyst IP | 192.168.71.128 |
| Target IP | 192.168.71.129 |
| Network interface | eth0 |
| Virtualisation | VMware |

## 4. Tools and Technologies

| Tool | Purpose |
|---|---|
| Nmap | Network reconnaissance and service detection |
| Wireshark | Network packet inspection |
| tcpdump | Network traffic capture |
| Python 3 | Automation and scripting |
| Scapy | Packet parsing and analysis |
| Kali Linux | Security testing environment |
| OWASP BWA | Intentionally vulnerable lab target |

## 5. Project Structure

```text
BWA-Project/
│
├── packet_analyzer.py
├── README.md
├── .gitignore
│
├── evidence/
│   └── nmap-service-detection.txt
│
├── reports/
│   └── security-findings.txt
│
├── scans/
│   ├── bwa-service-scan.xml
│   ├── bwa-service-scan.nmap
│   └── bwa-service-scan.gnmap
│
└── wireshark/
    ├── bwa-network-analysis.pcapng
    └── bwa-target-traffic.pcap
```

## 6. Methodology

### 6.1 Network Reconnaissance

Nmap was used to identify open TCP ports and detect services running on the authorised lab target.

The scan identified nine open TCP ports:

| Port | Service identified |
|---|---|
| 22 | OpenSSH |
| 80 | Apache HTTP |
| 139 | Samba / NetBIOS |
| 143 | Courier IMAP |
| 443 | Apache HTTPS |
| 445 | Samba / SMB |
| 5001 | Java serialization signature |
| 8080 | Apache Tomcat |
| 8081 | Jetty |

The service-detection results identified several legacy software versions requiring further security assessment.

### 6.2 Network Traffic Capture and Analysis

Wireshark and tcpdump were used to capture and inspect network traffic between the Kali analyst machine and the OWASP BWA target.

Wireshark display filters were used to investigate TCP communication:

| Display filter | Purpose |
|---|---|
| `ip.addr == 192.168.71.129` | Traffic involving the target |
| `tcp.flags.syn == 1 && tcp.flags.ack == 0` | Initial TCP SYN requests |
| `tcp.flags.syn == 1 && tcp.flags.ack == 1` | TCP SYN/ACK responses |
| `tcp.flags.reset == 1` | TCP reset packets |

This exercise provided practical experience in identifying TCP connection activity and examining packet behaviour.

### 6.3 Python and Scapy Packet Analysis

A custom Python script was developed using Scapy to automate packet analysis from a saved capture file.

The script performs the following operations:

- Reads packet capture files.
- Identifies IP and TCP packets.
- Filters traffic involving the target.
- Classifies TCP flags.
- Counts packets by TCP classification.
- Generates port-level traffic statistics.

This demonstrates the application of Python scripting to basic network security monitoring and traffic analysis.

## 7. Traffic Analysis Results

The packet analyser processed the following captured traffic:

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

The TCP classifications account for all 575 TCP packets involving the target.

## 8. Port-Level Traffic Analysis

The script also generated packet counts associated with target service ports.

| Port | Packet count |
|---|---:|
| 22 | 12 |
| 80 | 164 |
| 139 | 21 |
| 443 | 179 |
| 445 | 14 |
| 8080 | 88 |
| 8081 | 97 |

These figures represent packets associated with the respective target service ports, not unique connections.

## 9. Security Observations

The assessment identified the following areas requiring further investigation:

1. Multiple network services were exposed by the target.
2. Legacy software versions were identified during service detection.
3. SSH, HTTP, HTTPS, SMB, NetBIOS and IMAP services were available.
4. A Java serialization stream signature was identified on port 5001.
5. TCP reset packets were present in the captured traffic.
6. Packet counts alone do not establish exploitation or system compromise.

## 10. Defensive Recommendations

- Review exposed network services and disable unnecessary services.
- Upgrade outdated software to supported versions.
- Restrict access to administrative services.
- Review SMB and Samba permissions.
- Enforce strong SSH authentication.
- Monitor network traffic and system logs.
- Investigate the Java serialization service on port 5001.
- Validate vulnerabilities before assigning severity.

## 11. Skills Demonstrated

**Network Security**
- Network reconnaissance
- TCP/IP fundamentals
- Port and service identification
- TCP connection analysis

**Security Tools**
- Nmap
- Wireshark
- tcpdump

**Programming and Automation**
- Python scripting
- Scapy packet analysis
- TCP flag classification
- Port-level traffic counting

**Security Analysis**
- Network traffic investigation
- Security observations
- Defensive recommendations
- Technical documentation

## 12. Project Outcome

Successfully completed an authorised network reconnaissance and defensive traffic analysis exercise in a controlled laboratory environment.

Developed a Python/Scapy packet analyser that automated TCP traffic classification and port-level packet counting.

The project demonstrates practical experience with network security tools, Linux, Python automation and foundational defensive security investigation techniques.

## 13. Disclaimer

This project was conducted in an authorised, controlled laboratory environment using OWASP Broken Web Applications.

The target is intentionally vulnerable and was used strictly for educational and defensive cybersecurity learning.

No unauthorised systems were tested.

---

**Author:** Cybersecurity Learner  
**Project:** Network Reconnaissance & Defensive Traffic Analysis Lab
