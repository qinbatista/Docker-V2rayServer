"""Load a private server configuration and export a matching client profile."""

import argparse
import json
import os
from pathlib import Path
import secrets
import tempfile
import uuid


CUSTOM_CONFIG = Path("/etc/v2ray/config.json")
GENERATED_CONFIG = Path("/var/lib/v2ray/config.json")
CORE = "/usr/local/bin/v2ray"


def generate_config(path):
    """Publish one complete private configuration on a new data volume."""
    if path.exists():
        return path

    account = {"id": str(uuid.uuid4()), "alterId": 0}
    kcp = {
        "mtu": 1350,
        "tti": 20,
        "uplinkCapacity": 20,
        "downlinkCapacity": 20,
        "congestion": True,
        "seed": secrets.token_urlsafe(32),
    }
    listeners = {
        7000: {"network": "ws", "wsSettings": {"path": "/"}},
        7001: {"network": "mkcp", "kcpSettings": {**kcp, "header": {"type": "dtls"}}},
        7002: {"network": "mkcp", "kcpSettings": {**kcp, "header": {"type": "none"}}},
    }
    profile = {
        "log": {"loglevel": "warning", "access": "none"},
        "inbounds": [
            {"port": port, "protocol": "vmess", "settings": {"clients": [account]}, "streamSettings": stream}
            for port, stream in listeners.items()
        ],
        "outbounds": [{"protocol": "freedom"}],
    }
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, encoding="utf-8") as candidate:
        json.dump(profile, candidate, indent=2)
        candidate.write("\n")
        candidate.flush()
        os.fsync(candidate.fileno())
        try:
            os.link(candidate.name, path)
        except FileExistsError:
            # A concurrent first start has already published the volume configuration.
            pass
    return path


def client_profile(path, host, port):
    """Export a loopback SOCKS client for a VMess listener."""
    server = json.loads(path.read_text(encoding="utf-8"))
    listener = next((item for item in server["inbounds"] if item["port"] == port and item["protocol"] == "vmess"), None)
    if listener is None:
        raise SystemExit(f"The server configuration has no VMess listener on port {port}.")
    account = listener["settings"]["clients"][0]
    return {
        "log": {"loglevel": "warning"},
        "inbounds": [{"listen": "127.0.0.1", "port": 10808, "protocol": "socks", "settings": {"udp": True}}],
        "outbounds": [{
            "protocol": "vmess",
            "settings": {"vnext": [{"address": host, "port": port, "users": [{"id": account["id"], "alterId": account.get("alterId", 0), "security": "auto"}]}]},
            "streamSettings": listener.get("streamSettings", {}),
        }],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command")
    export = commands.add_parser("client-config", help="Print a client JSON profile")
    export.add_argument("host", help="Public hostname or IP of this server")
    export.add_argument("--port", type=int, default=7001)
    arguments = parser.parse_args()

    if arguments.command == "client-config":
        path = CUSTOM_CONFIG if CUSTOM_CONFIG.exists() else GENERATED_CONFIG
        print(json.dumps(client_profile(path, arguments.host, arguments.port), indent=2))
    else:
        path = CUSTOM_CONFIG if CUSTOM_CONFIG.exists() else generate_config(GENERATED_CONFIG)
        os.execv(CORE, [CORE, "run", "-c", str(path)])


if __name__ == "__main__":
    main()
