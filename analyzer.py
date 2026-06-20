def read_scan(filename):
    with open(filename, "r") as file:
        return file.readlines()
risk_db = {
    "ftp": "HIGH RISK - Credentials transmitted in plaintext",
    "telnet": "HIGH RISK - Unencrypted remote access",
    "ssh": "MEDIUM RISK - Keep software updated and use key authentication",
    "http": "MEDIUM RISK - Check for web vulnerabilities",
    "https": "LOW RISK - Secure communication enabled"
}
scan_lines = read_scan("scan.txt")
print("\nSecurity Report\n")
for line in scan_lines:
    if "/tcp" in line and "open" in line:
        print("\n" + line.strip())
        parts = line.split()
        if len(parts) >= 3:
            service = parts[2].lower()
            if service in risk_db:
                print(risk_db[service])
            else:
                print("UNKNOWN SERVICE - Manual review required")
report = f""
{chr(10).join(service)}
with open("report.txt", "w") as file:
    file.write(report)
print("Report generated: report.txt")
