"""Static fail-closed checks for the limited loopback-only MeshCentral lab.

This intentionally checks a *narrow* known configuration; it is not an audit.
"""
from pathlib import Path
import re

REQUIRED = {
    "ALLOW_NEW_ACCOUNTS": "false",
    "ALLOW_PLUGINS": "false",
    "DYNAMIC_CONFIG": "false",
    "TLS_OFFLOAD": "false",
}


def validate_compose(content: str) -> list[str]:
    errors = []
    if re.search(r"\bimage:\s*\S+:latest\b", content):
        errors.append("Avoid floating latest images; review and pin an upstream release")
    if re.search(r"\bprivileged:\s*true\b", content, re.I):
        errors.append("Privileged containers are not permitted")
    if not re.search(r"profiles:\s*\[lab\]", content):
        errors.append("Explicit lab profile is required")
    if not re.search(r"['\"]127\.0\.0\.1:8443:443['\"]", content):
        errors.append("Port must be restricted to 127.0.0.1:8443:443")
    exposed = re.findall(r"^\s*-\s*['\"]?(\d+\.\d+\.\d+\.\d+:\d+:\d+|\d+:\d+)['\"]?\s*$", content, re.M)
    if exposed != ["127.0.0.1:8443:443"]:
        errors.append("Only one loopback mapping is permitted")
    for key, val in REQUIRED.items():
        if not re.search(rf"^\s*{key}:\s*['\"]?{val}['\"]?\s*$", content, re.M | re.I):
            errors.append(f"Missing or unsafe setting: {key}={val}")
    if re.search(r"\b(network_mode:\s*host|pid:\s*host)\b", content):
        errors.append("Host network or PID not permitted")
    return errors


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    errors = validate_compose((root / "deploy/compose.lab.yml").read_text(encoding="utf-8"))
    if errors:
        for e in errors:
            print("ERROR:", e)
        raise SystemExit(1)
    print("OK: local laboratory configuration policy checks passed")


if __name__ == "__main__":
    main()
