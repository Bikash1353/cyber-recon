import requests
import socket
import sys

def scan_target(target_url):
    print(f"\n[+] Starting Recon on: {target_url}")
    
    # 1. IP Address Lookup
    try:
        hostname = target_url.replace("https://", "").replace("http://", "").split('/')[0]
        ip_address = socket.gethostbyname(hostname)
        print(f"[*] Target IP Address: {ip_address}")
    except Exception as e:
        print(f"[-] Could not resolve IP: {e}")
        return

    # 2. HTTP Header Analysis
    try:
        response = requests.get(target_url, timeout=5)
        print("\n[*] HTTP Response Headers:")
        for header, value in response.headers.items():
            print(f"    {header}: {value}")
            
        # Security Header Check
        print("\n[*] Security Headers Check:")
        security_headers = ["Content-Security-Policy", "X-Frame-Options", "X-Content-Type-Options", "Strict-Transport-Security"]
        for sec_header in security_headers:
            if sec_header in response.headers:
                print(f"    [✓] {sec_header} is present.")
            else:
                print(f"    [✗] Missing Security Header: {sec_header}")
                
    except requests.exceptions.RequestException as e:
        print(f"[-] Connection Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python recon_tool.py <target_url>")
        print("Example: python recon_tool.py https://example.com")
    else:
        scan_target(sys.argv[1])
