"""Scan Git index blobs without printing values or file contents."""
import re
import subprocess
import sys

PATTERN = re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|AIza[0-9A-Za-z_-]{35}|'
                     rb'ya29\.[A-Za-z0-9_-]{12,}|1//[A-Za-z0-9_-]{20,}|GOCSPX-[A-Za-z0-9_-]{12,}|'
                     rb'"(?:access_token|refresh_token|client_secret|private_key)"\s*:\s*"[^"]{6,}"')
PRIVATE = re.compile(r'(^|/)(client_secret[^/]*|credentials[^/]*|token[^/]*|CHANNEL_CONFIG)\.json$|'
                     r'(^|/)(analytics_private|\.youtube-local|channel/private)/|\.sqlite(?:-wal|-shm)?$', re.I)


def main():
    paths = subprocess.check_output(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMRT", "-z"])
    hits = 0
    for raw in paths.split(b"\0"):
        if raw:
            name = raw.decode("utf-8")
            blob = subprocess.check_output(["git", "show", ":" + name])
            if PRIVATE.search(name) or PATTERN.search(blob):
                hits += 1
    print("Staged files flagged:", hits)
    return int(bool(hits))


if __name__ == "__main__":
    sys.exit(main())
