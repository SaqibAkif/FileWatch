# GreenField Co-op SOC Starter - Task 1
Intern: M Saqib Akif | Technology: Cyber Security | Client: Ezitech

## What I Did
Python script generate_logs.py se 3 sample logs banaye: auth.log, access.log, windows_events.log.
grep aur awk se failed logins, odd status codes aur off-hours activity nikali.
BASELINE.md me normal kya hai wo plain words me likha.

## Files
- generate_logs.py - Generator
- auth.log, access.log, windows_events.log - Sample logs
- triage_commands.txt - Commands + Outputs
- BASELINE.md - Baseline

## How to Run
python generate_logs.py
grep "Failed password" auth.log