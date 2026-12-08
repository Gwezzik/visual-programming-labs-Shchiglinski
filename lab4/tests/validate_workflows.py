#!/usr/bin/env python3
"""Static validation of n8n workflow export JSON files (no Docker required)."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
FLOW_DIR = ROOT / "flows"
errors = []
files = sorted(FLOW_DIR.glob("*.json"))

if len(files) < 13:
    errors.append(f"Expected at least 13 workflow exports, found {len(files)}")

for path in files:
    try:
        wf = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.name}: invalid JSON: {exc}")
        continue

    nodes = wf.get("nodes", [])
    names = [n.get("name") for n in nodes]
    ids = [n.get("id") for n in nodes]

    if not wf.get("name"):
        errors.append(f"{path.name}: workflow name missing")
    if "Shchiglinski" not in wf.get("name", "") or "УИР-241" not in wf.get("name", ""):
        errors.append(f"{path.name}: workflow name must include surname and group")
    if not nodes:
        errors.append(f"{path.name}: no nodes")
    if len(names) != len(set(names)):
        errors.append(f"{path.name}: duplicate node names")
    if len(ids) != len(set(ids)):
        errors.append(f"{path.name}: duplicate node IDs")

    node_names = set(names)
    for source, output_map in wf.get("connections", {}).items():
        if source not in node_names:
            errors.append(f"{path.name}: connection source {source!r} missing")
        for connection_type, branches in output_map.items():
            for branch in branches:
                for target in branch:
                    if target.get("node") not in node_names:
                        errors.append(
                            f"{path.name}: target {target.get('node')!r} from {source!r} missing"
                        )

    if wf.get("active") is not False:
        errors.append(f"{path.name}: imported workflow should be inactive by default")

required = [
    "flow-01-manual-set.json",
    "flow-02-code.json",
    "flow-03-if.json",
    "flow-04-set.json",
    "flow-05-http.json",
    "flow-06-schedule.json",
    "flow-09-redis.json",
    "flow-10-redis.json",
    "flow-11-notes-get-all.json",
    "flow-12-notes-create.json",
    "flow-13-notes-get-one.json",
    "flow-14-notes-update.json",
    "flow-15-notes-delete.json",
]
for name in required:
    if not (FLOW_DIR / name).exists():
        errors.append(f"required workflow missing: {name}")

if errors:
    print("FAILED")
    for error in errors:
        print("-", error)
    sys.exit(1)

print(f"OK: {len(files)} JSON workflow exports; node IDs and connection graphs are valid.")
