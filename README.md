# Cloud SIEM–SOAR Honeynet with Python Log Analytics

## Overview
This project implements a cloud-based honeynet integrated with a Security Information and Event Management (SIEM) platform and Security Orchestration, Automation, and Response (SOAR) workflows. Internet-exposed services are deployed to attract real-world malicious traffic, which is parsed and enriched using a custom Python analytics pipeline before being ingested into the SIEM.

The system enables threat detection, automated response, and visualization of attacker behavior, demonstrating hands-on experience with security telemetry engineering, detection logic, and incident response automation.

---

## Architecture
- Internet-facing Linux virtual machine (honeypot)
- Nginx web server logging malicious HTTP requests
- Python-based log parsing and enrichment pipeline
- Structured JSON security events
- SIEM ingestion, dashboards, and detection rules
- SOAR playbooks for automated incident response

---

## Technologies Used
- Linux (Ubuntu)
- Nginx
- Python (log parsing, enrichment, aggregation)
- Cloud Platform (Azure / AWS)
- SIEM (Azure Sentinel / Elastic / Splunk)
- SOAR (Sentinel Playbooks / Logic Apps)
- KQL / Log Query Language
- Git & GitHub

---

## Python Log Analytics Pipeline
A custom Python pipeline processes raw Nginx access logs and converts them into structured, SIEM-ready events. The pipeline performs:

- Regex-based log parsing
- Field extraction (source IP, timestamp, method, path, status code)
- User-Agent parsing
- Request frequency analysis
- Behavioral tagging (e.g., path enumeration)
- JSON normalization for SIEM ingestion
