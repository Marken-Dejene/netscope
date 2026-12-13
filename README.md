# NETSCOPE
### Network Analysis & Intelligence Tool

NETSCOPE is an open-source Python network analysis tool designed to inspect packet captures, identify network protocols, analyze traffic statistics, and generate useful network intelligence reports.

Built with Python, Scapy, Typer, and Rich.

---

## Features

### Currently implemented

- **PCAP Analysis** — Analyze saved `.pcap` packet capture files.
- **Protocol Identification** — Identify DNS, TCP, UDP, ICMP, and other IP traffic.
- **IP Address Analysis** — Identify top source and destination IP addresses.
- **Traffic Statistics** — Calculate packet counts and total traffic size.
- **Terminal Interface** — Display readable analysis results using Rich.
- **JSON Export** — Export analysis results to JSON.
- **CLI Commands** — Manage the application through a command-line interface.

### Planned features

- Live network traffic monitoring.
- IPv6 protocol analysis improvements.
- Authorized local network device discovery.
- Network anomaly detection.
- Interactive terminal dashboard.
- CSV and HTML report generation.
- Advanced traffic statistics and visualizations.

---

## Project Preview

Example packet analysis:

```text
NETSCOPE NETWORK ANALYSIS

File: sample.pcap
Total packets: 2
Total traffic: 125 bytes

Protocol Distribution
---------------------
DNS       1
TCP       1

Top Source IP Addresses
-----------------------
192.168.1.10    2

Top Destination IP Addresses
----------------------------
8.8.8.8         1
93.184.216.34   1
```

---

## Requirements

- Python 3
- pip
- Git
- Windows, Linux, or macOS

Dependencies:

- Scapy
- Rich
- Typer
- Psutil
- Pytest

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Marken-Dejene/netscope.git
```

### 2. Enter the project directory

```bash
cd netscope
```

### 3. Create a virtual environment

Windows:

```cmd
py -m venv .venv
.venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Usage

NETSCOPE currently runs as a Python module.

### Display help

```bash
python -m netscope.main --help
```

### Display version

```bash
python -m netscope.main version
```

### Check application status

```bash
python -m netscope.main status
```

### Analyze a PCAP file

```bash
python -m netscope.main analyze sample.pcap
```

### Export analysis to JSON

```bash
python -m netscope.main analyze sample.pcap --output reports/report.json
```

---

## Creating a Test PCAP

You can generate a small sample capture using Scapy:

```python
from scapy.all import Ether, IP, TCP, UDP, DNS, DNSQR, wrpcap

packets = [
    Ether() / IP(src="192.168.1.10", dst="8.8.8.8") /
    UDP(sport=53000, dport=53) /
    DNS(rd=1, qd=DNSQR(qname="example.com")),

    Ether() / IP(src="192.168.1.10", dst="93.184.216.34") /
    TCP(sport=51515, dport=443, flags="S")
]

wrpcap("sample.pcap", packets)

print("Sample capture created.")
```

Run the script and then analyze the generated file.

---

## Project Structure

```text
netscope/
│
├── netscope/
│   ├── __init__.py
│   ├── main.py
│   ├── analyzer.py
│   ├── core/
│   ├── modules/
│   └── utils/
│
├── tests/
├── docs/
├── examples/
├── reports/
├── scripts/
│
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

Some planned directories and modules are under development.

---

## Windows Packet Capture

NETSCOPE supports offline PCAP analysis without requiring live packet capture.

For live packet capture on Windows, install [Npcap](https://npcap.com/).

The Scapy warning `No libpcap provider available` indicates that a packet-capture provider is unavailable. Offline analysis can still work.

---

## Security & Responsible Use

NETSCOPE is intended for educational purposes, network troubleshooting, and authorized network analysis.

- Only inspect networks and traffic you own or have permission to analyze.
- Do not use network discovery or monitoring against unauthorized systems.
- Treat packet captures as potentially sensitive data.
- Avoid committing private PCAP files or credentials to GitHub.

---

## Development Roadmap

- [x] Initial Python CLI
- [x] Application status and version commands
- [x] Offline PCAP analysis
- [x] Protocol statistics
- [x] Source and destination IP statistics
- [x] JSON report export
- [ ] Automated test suite
- [ ] Live network monitoring
- [ ] Authorized device discovery
- [ ] Anomaly detection
- [ ] Interactive terminal dashboard
- [ ] CSV and HTML reports
- [ ] First stable release

---

## Contributing

Contributions, bug reports, feature suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Run the tests.
5. Submit a pull request.

---

## License

This project is intended to be released under the MIT License. See the `LICENSE` file for details.

---

## Author

**Marken Dejene Assefa**

GitHub: [@Marken-Dejene](https://github.com/Marken-Dejene)

Project: [NETSCOPE](https://github.com/Marken-Dejene/netscope)

---

**NETSCOPE — Understand Your Network.**
