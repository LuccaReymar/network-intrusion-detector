# Network Intrusion Detector

A Python tool that uses Scapy to detect port scans and ARP spoofing in live traffic, tested in an isolated Docker lab. Alerts are stored in SQLite.

## Safety

The lab runs on an internal Docker network (`internal: true`) with no route to the internet or to your local network. Run the attack tools only inside it. The victim container uses a weak password (`password123`) on purpose so the brute force test has something to find. It is not a real credential.

## Lab architecture

| Container | Role | IP |
|-----------|------|----|
| attacker | nmap, hping3, hydra, dsniff | 172.28.0.10 |
| victim | SSH and nginx | 172.28.0.20 |
| victim2 | Second host for ARP spoofing tests | 172.28.0.21 |
| detector | Scapy sniffer, shares victim's network namespace | 172.28.0.20 |

The detector uses `network_mode: "service:victim"`, so it sees every packet the victim sends or receives. It cannot see traffic between the attacker and victim2.

## Setup

Requirements: Docker Desktop with Compose. On Windows, run the commands from PowerShell or from Ubuntu with WSL integration enabled.

    docker compose up -d --build
    docker compose ps
    docker compose exec detector python sniffer.py

Verify the lab by running `docker compose exec attacker nmap -sS victim` in a second terminal. The detector should print a burst of SYN packets from 172.28.0.10.

## Detection rules

(Fill in each rule as you finish it.)

### Port scan
- Logic: distinct destination ports per source IP within a sliding window
- Threshold: N ports in M seconds
- Why these values: what you tried and why you settled on them

### ARP spoofing
- Logic: ...

## Test scenarios and results

| Scenario | Tool and flags | Runs | Detected | Avg. time to alert |
|----------|----------------|------|----------|--------------------|
| SYN scan | nmap -sS | | | |

Benign traffic: how many sessions, how many false positives.

## Limitations

What the detector misses and why, for example slow scans that stay under the window threshold. Be specific.

## Project layout

    docker-compose.yml
    attacker/  victim/  detector/
    samples/   small example pcaps