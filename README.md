# Network Log Checker

![Tests](https://github.com/rabiyafati/network-log-checker/actions/workflows/tests.yml/badge.svg)

A Python script that reads a network device log and shows which problems to look at first. It uses Cisco-style log lines and needs no extra libraries.

## Run it

You need Python 3.

```bash
git clone https://github.com/rabiyafati/network-log-checker.git
cd network-log-checker
python log_checker.py sample.log
```

Part of the output:

```
Problems (level 3 or more serious): 4
  2026-12-16 09:14:02  R1   Error     Interface GigabitEthernet0/1, changed state to down
  2026-12-16 09:41:00  R2   Critical  Memory allocation of 65536 bytes failed
  2026-12-16 09:52:18  R1   Error     Interface GigabitEthernet0/1, changed state to up
  2026-12-16 10:05:33  SW1  Alert     Fan 2 has failed

Check first: R1 (2 problems)
```

Use `--level 4` to include warnings, such as failed logins.

## How it works

1. A regular expression splits each line into time, device, severity and message.
2. Severity runs from 0 (Emergency) to 7 (Debug), so a lower number is more serious.
3. The script keeps the serious lines and counts them for each device.

Lines it can't read are skipped and counted, so nothing is hidden.

## Run the tests

```bash
pip install pytest
python -m pytest
```

## Next steps

- Read logs straight from a device over SSH with Netmiko
- Save the report as a CSV file

The sample log is made up and contains no real network data.
