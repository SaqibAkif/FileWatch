import random
from datetime import datetime, timedelta

normal_users = ["ali", "ayesha", "manager", "saqib", "fatima"]
normal_ips = ["192.168.1.10", "192.168.1.11", "192.168.1.12", "192.168.1.20"]
attacker_ip = "203.0.113.45"
start = datetime(2026, 12, 4, 8, 0, 0)

with open("auth.log", "w") as f:
    for i in range(60):
        t = start + timedelta(minutes=i*10)
        ts = t.strftime("%b %d %H:%M:%S")
        if i % 6 == 0:
            f.write(f"{ts} greenfield sshd[1234]: Failed password for root from {attacker_ip} port 22 ssh2\n")
        elif i % 7 == 0:
            t2 = t.replace(hour=2, minute=15)
            ts2 = t2.strftime("%b %d %H:%M:%S")
            f.write(f"{ts2} greenfield sshd[1234]: Accepted password for {random.choice(normal_users)} from {random.choice(normal_ips)} port 22 ssh2\n")
        else:
            f.write(f"{ts} greenfield sshd[1234]: Accepted password for {random.choice(normal_users)} from {random.choice(normal_ips)} port 22 ssh2\n")

with open("access.log", "w") as f:
    pages = ["/", "/home", "/members", "/contact", "/form"]
    for i in range(60):
        t = start + timedelta(minutes=i*8)
        ts = t.strftime("%d/%b/%Y:%H:%M:%S +0000")
        ip = random.choice(normal_ips)
        page = random.choice(pages)
        code = 200
        if i % 8 == 0:
            ip = attacker_ip; page = "/admin"; code = 404
        if i % 10 == 0:
            ip = attacker_ip; page = "/login.php?id=' OR '1'='1"; code = 500
        if i % 12 == 0:
            ip = attacker_ip; page = "/<script>alert(1)</script>"; code = 403
        f.write(f'{ip} - - [{ts}] "GET {page} HTTP/1.1" {code} 1234\n')

with open("windows_events.log", "w") as f:
    for i in range(20):
        t = start + timedelta(minutes=i*30)
        ts = t.strftime("%Y-%m-%d %H:%M:%S")
        if i % 5 == 0:
            f.write(f"{ts} EventID=4625 LogonType=3 AccountName=Administrator Source=SECURITY Result=FAILURE Failed logon from {attacker_ip}\n")
        else:
            f.write(f"{ts} EventID=4624 LogonType=2 AccountName={random.choice(normal_users)} Source=SECURITY Result=SUCCESS User logged on\n")

print("3 files created")