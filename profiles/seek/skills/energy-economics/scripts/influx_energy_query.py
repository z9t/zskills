#!/usr/bin/env python3
"""
influx_energy_query.py — Query Dr Tim's InfluxDB for energy economics data.

Usage (run from Mac mini or any machine with SSH to Pi):
  python3 influx_energy_query.py --days 7       # last 7 days summary
  python3 influx_energy_query.py --spikes        # detect price spikes
  python3 influx_energy_query.py --costs         # daily cost breakdown

Requires: influxdb-client Python package
  pip install influxdb-client
"""

import argparse
import subprocess
import json
import sys
from datetime import datetime, timedelta, timezone

# Configuration
PI_HOST = "192.168.4.75"
PI_USER = "tim"
INFLUX_BUCKET = "Home_energy/Home"
INFLUX_ORG = "Home"
# Token retrieved from HA container config at runtime on Pi
# This script assumes influx CLI is authenticated on the Pi

QUERIES = {
    "daily_summary": '''
        from(bucket: "{bucket}")
        |> range(start: -{days}d)
        |> filter(fn: (r) => r._measurement == "energy")
        |> aggregateWindow(every: 1d, fn: sum)
    ''',
    "wholesale_prices": '''
        from(bucket: "{bucket}")
        |> range(start: -{days}d)
        |> filter(fn: (r) => r._measurement == "wholesale_price")
        |> aggregateWindow(every: 30m, fn: mean)
    ''',
    "spike_detection": '''
        from(bucket: "{bucket}")
        |> range(start: -{days}d)
        |> filter(fn: (r) => r._measurement == "wholesale_price")
        |> filter(fn: (r) => r._value > 1.0)
        |> aggregateWindow(every: 30m, fn: max)
    ''',
}

def ssh_query(query: str, days: int = 7) -> dict:
    """Run an InfluxDB query on the Pi via SSH."""
    q = query.format(bucket=INFLUX_BUCKET, days=days)
    cmd = [
        "ssh", f"{PI_USER}@{PI_HOST}",
        f"influx query '{q}' --org {INFLUX_ORG} --raw"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        return {"error": result.stderr.strip()}
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"raw": result.stdout}

def detect_spikes(days: int = 30) -> list:
    """Find wholesale price spikes above $1/kWh."""
    data = ssh_query(QUERIES["spike_detection"], days)
    # Simplified — real implementation parses Influx CSV output
    return data

def daily_costs(days: int = 7) -> dict:
    """Calculate daily energy costs from InfluxDB data."""
    data = ssh_query(QUERIES["daily_summary"], days)
    return data

def main():
    parser = argparse.ArgumentParser(description="Query Dr Tim's energy InfluxDB")
    parser.add_argument("--days", type=int, default=7, help="Days to look back")
    parser.add_argument("--spikes", action="store_true", help="Detect price spikes")
    parser.add_argument("--costs", action="store_true", help="Daily cost breakdown")
    args = parser.parse_args()

    if args.spikes:
        result = detect_spikes(args.days)
    elif args.costs:
        result = daily_costs(args.days)
    else:
        result = ssh_query(QUERIES["daily_summary"], args.days)

    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
