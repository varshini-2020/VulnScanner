# Python Vulnerability Scanner

A simple Python script to scan websites for basic vulnerabilities like SQL Injection (SQLi) and Cross-Site Scripting (XSS) by testing common payloads.

## Features

- Scans a given URL for potential SQL Injection and XSS vulnerabilities.
- Uses Python `requests` library to send HTTP requests.
- Simple regex-based detection of vulnerability indicators in responses.
- Easy to run from the command line with minimal setup.

## Requirements

- Python 3.x
- `requests` library (`pip install requests`)

## Usage

1. Clone or download the repository.
2. Open terminal/command prompt and navigate to the project folder.
3. Run the scanner script:

   ```bash
   python scanner.py
