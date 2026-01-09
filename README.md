# siem-from-scratch

# Cloud SIEM Honeynet

## Overview
This project implements a cloud-based Security Information and Event Management (SIEM) honeynet designed to collect, analyze, and visualize real-world attack traffic. The system deploys exposed services and decoy endpoints to attract malicious activity, ingest logs, and support threat-hunting and detection use cases.

The goal of this project is to demonstrate hands-on experience with cloud security monitoring, log ingestion pipelines, and adversary behavior analysis.

---

## Architecture
- Cloud-hosted Linux virtual machine exposed to the internet
- Nginx web server with decoy endpoints (e.g., /admin)
- Log ingestion into a centralized SIEM
- Detection rules and queries for malicious behavior
- Optional visualization/dashboard layer

---

## Technologies Used
- Linux (Ubuntu)
- Nginx
- Cloud Platform (Azure / AWS)
- SIEM (Azure Sentinel / custom log pipeline)
- Bash / PowerShell
- KQL / Log Query Language
- Git & GitHub

---

## Data Collected
- Source IP addresses
- Timestamped access logs
- Requested paths and payloads
- HTTP methods
- User-Agent strings
- Authentication attempt metadata (when applicable)

---

## Detection & Analysis
- Brute-force and credential-stuffing attempts
- Path enumeration (e.g., /admin, /login)
- Suspicious user-agent patterns
- High-frequency request behavior
- Geo-IP analysis (optional)

---

## Setup Instructions
1. Provision a cloud Linux VM
2. Install and configure Nginx
3. Enable access and error logging
4. Forward logs to the SIEM
5. Create detection queries and dashboards
6. Monitor live attack traffic

---
