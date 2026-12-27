import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

MAX_FAILURES = 10
MIN_ACCOUNTS = 3


def read_log(path):
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    return sorted(rows, key=lambda row: row["time"])


def too_many_failures(rows):
    failures = Counter(row["ip"] for row in rows if row["result"] == "failure")
    return {ip: count for ip, count in failures.most_common() if count > MAX_FAILURES}


def failed_then_got_in(rows):
    failed_accounts = defaultdict(set)
    found = []
    for row in rows:
        ip, user = row["ip"], row["username"]
        if row["result"] == "failure":
            failed_accounts[ip].add(user)
        elif len(failed_accounts[ip]) >= MIN_ACCOUNTS and user not in failed_accounts[ip]:
            found.append((ip, sorted(failed_accounts[ip]), user, row["time"]))
    return found


def main():
    default_log = Path(__file__).with_name("login_log.csv")
    rows = read_log(sys.argv[1] if len(sys.argv) > 1 else default_log)

    print(f"IP addresses with more than {MAX_FAILURES} failed logins:")
    for ip, count in too_many_failures(rows).items():
        print(f"  {ip}  {count} failures")

    print("\nExtra check - failed on several accounts, then got into another:")
    for ip, accounts, user, time in failed_then_got_in(rows):
        print(f"  {ip}  failed on {', '.join(accounts)}, then logged in as {user} at {time}")


if __name__ == "__main__":
    main()
