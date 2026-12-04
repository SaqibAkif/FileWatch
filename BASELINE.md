# GreenField Co-op - Baseline: What Normal Looks Like
Intern: M Saqib Akif | Date: 04 Dec 2026

## 1. Normal Login Times
Normal logins 8 AM - 6 PM. Users: ali, ayesha, manager, saqib, fatima.
Normal IPs: 192.168.1.10 to 192.168.1.20 (Office IPs)
Raat 2 baje login normal NAHI hai.

## 2. Normal Web Activity
Pages: /, /home, /members, /contact, /form
Status 200 = Normal (85% traffic). Baar baar 404, 500, 403 normal nahi.

## 3. Normal Windows Events
4624 = Success - Normal
4625 = Failed - 1-2 baar normal, 4+ ek IP se attack hai.

## 4. What Stood Out
1. 203.0.113.45 se 10x root Failed password - Brute-force
2. Usi IP se /admin pe baar baar 404
3. SQL Injection: /login.php?id=' OR '1'='1 - 500
4. XSS: /<script>alert(1)</script> - 403
5. Raat 02:15 login - Off-hours
6. Windows me 4x Event 4625

## 5. Why This Matters
Normal pata hoga to hi attack pehchana jayega.