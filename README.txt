# AI-Powered Nmap Security Analyzer

## Overview

The AI-Powered Nmap Security Analyzer is a beginner-friendly cybersecurity automation project built using Python and Nmap. The project demonstrates how raw network scan results can be processed automatically to generate structured security reports.

The primary objective of this project is to understand the workflow behind cybersecurity automation and AI-assisted security analysis. Rather than manually reviewing Nmap output, the program reads scan results, extracts useful information, organizes the data, and generates a report.

---

## Project Goals

* Learn Python file handling.
* Understand Nmap scan output.
* Practice data parsing and extraction.
* Automate basic security analysis.
* Build a foundation for future AI integration.

---

## Technologies Used

* Python 3
* Nmap
* Linux (Kali Linux)
* Virtual Environment (venv)

---

## Project Structure

```text
AI-Nmap-Analyzer/
│
├── analyzer.py
├── scan.txt
├── report.txt
├── prompt.txt
└── venv/
```

---

## Workflow

### Step 1: Generate an Nmap Scan

Run the following command:

```bash
nmap -sV scanme.nmap.org > scan.txt
```

Explanation:

* `-sV` enables service version detection.
* Output is redirected into `scan.txt`.

Example output:

```text
22/tcp open ssh OpenSSH 8.2
80/tcp open http Apache 2.4
443/tcp open https
```

---

### Step 2: Read the Scan File

The program opens the scan file and reads its contents.

```python
def read_scan(filename):
    with open(filename, "r") as file:
        return file.readlines()
```

Purpose:

* Load scan results into memory.
* Store each line separately for processing.

---

### Step 3: Identify Open TCP Ports

The program iterates through every line and checks whether it contains an open TCP service.

```python
for line in scan_lines:
    if "/tcp" in line and "open" in line:
```

Purpose:

* Ignore unnecessary lines.
* Focus only on active services.

---

### Step 4: Parse the Data

Each line is split into components.

```python
parts = line.split()
```

Example:

```python
[
    '22/tcp',
    'open',
    'ssh',
    'OpenSSH',
    '8.2'
]
```

---

### Step 5: Extract Useful Information

The program extracts:

* Port Number
* Service Name
* Service Version

```python
port = parts[0]
service = parts[2]
version = " ".join(parts[3:])
```

Example:

```text
Port: 22/tcp
Service: ssh
Version: OpenSSH 8.2
```

---

### Step 6: Store Structured Information

Extracted data is stored inside a list.

```python
services.append(
f"""
Port: {port}
Service: {service}
Version: {version}
"""
)
```

Purpose:

* Convert raw scan output into structured information.
* Prepare data for reporting.

---

### Step 7: Generate Security Report

The collected information is assembled into a report.

```python
report = f"""
========================
NMAP SECURITY REPORT
========================

{chr(10).join(services)}
"""
```

---

### Step 8: Save the Report

The final report is written to a text file.

```python
with open("report.txt", "w") as file:
    file.write(report)
```

Generated file:

```text
report.txt
```

Example output:

```text
========================
NMAP SECURITY REPORT
========================

Port: 22/tcp
Service: ssh
Version: OpenSSH 8.2

Port: 80/tcp
Service: http
Version: Apache 2.4
```

---

## Concepts Learned

### Python

* Functions
* Loops
* Lists
* File Handling
* String Manipulation
* Data Extraction

### Cybersecurity

* Nmap Scanning
* Service Enumeration
* Port Analysis
* Basic Security Reporting

### Automation

* Data Collection
* Data Filtering
* Data Parsing
* Data Transformation
* Report Generation

---

## Future Improvements

### Version 2

* Add Risk Classification
* Detect common insecure services
* Generate recommendations

### Version 3

* Integrate OpenAI API
* Generate AI-powered security assessments
* Provide detailed remediation guidance

### Version 4

* Build a Streamlit web interface
* Upload Nmap scans directly through a browser
* Generate downloadable reports

---

## Learning Outcome

This project demonstrates the fundamental workflow used in many cybersecurity automation systems:

```text
Raw Data
↓
Read
↓
Filter
↓
Parse
↓
Transform
↓
Report
```

The same workflow can be applied to:

* Nmap scans
* Firewall logs
* IDS alerts
* SIEM events
* Network traffic analysis

This project serves as a foundation for building advanced AI-assisted cybersecurity tools in the future.
