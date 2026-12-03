
import argparse
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone

API_URL = "http://localhost:8000/api/v1/alerts"

def send_alert(host_name, service_name, state, output):
    payload = {
        "host_name": host_name,
        "service_name": service_name,
        "state": state.upper(),
        "output": output
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            result = response.read().decode("utf-8")
            print(f"[{datetime.now(timezone.utc).isoformat()}] Alert sent: {result}")

    except (urllib.error.URLError, TimeoutError) as error:
        print(f"Failed to send alert: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Nagios to AutoOps alert integration")
    parser.add_argument("host_name")
    parser.add_argument("service_name")
    parser.add_argument("state")
    parser.add_argument("output")

    args = parser.parse_args()

    send_alert(
        args.host_name,
        args.service_name,
        args.state,
        args.output
    )
