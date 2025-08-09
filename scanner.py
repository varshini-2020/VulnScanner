import requests
import re

# Simple payloads to test
payloads = ["'", "\"", "<script>alert(1)</script>"]

def check_sql_injection(url):
    for payload in payloads:
        test_url = url + payload
        try:
            res = requests.get(test_url, timeout=5)
            if re.search(r"you have an error in your sql syntax|warning|mysql", res.text, re.I):
                print(f"[!] Possible SQL Injection vulnerability detected at {test_url}")
        except requests.exceptions.RequestException:
            print(f"[-] Could not connect to {test_url}")

def check_xss(url):
    for payload in payloads:
        test_url = url + payload
        try:
            res = requests.get(test_url, timeout=5)
            if payload in res.text:
                print(f"[!] Possible XSS vulnerability detected at {test_url}")
        except requests.exceptions.RequestException:
            print(f"[-] Could not connect to {test_url}")

def main():
    url = input("Enter URL (include http:// or https://): ").strip()
    if not url.startswith("http"):
        print("Please include http:// or https:// in the URL")
        return
    print(f"[*] Scanning {url} for vulnerabilities...\n")
    check_sql_injection(url)
    check_xss(url)
    print("\nScan complete.")

if __name__ == "__main__":
    main()
