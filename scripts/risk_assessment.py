"""Evaluate Terraform plan JSON blast radius and assign deployment risk level."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path


def assess_plan(plan_data: dict) -> dict:
    """Calculate change counts and classify risk as LOW, MEDIUM, or HIGH."""
    changes = plan_data.get("resource_changes", [])
    creates = updates = deletes = 0

    for item in changes:
        actions = item.get("change", {}).get("actions", [])
        if "delete" in actions:
            deletes += 1
        elif "update" in actions:
            updates += 1
        elif "create" in actions:
            creates += 1

    score = creates * 1 + updates * 2 + deletes * 5
    if deletes > 0 or score >= 25:
        risk_level = "HIGH"
    elif score >= 10:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "creates": creates,
        "updates": updates,
        "deletes": deletes,
        "risk_score": score,
        "risk_level": risk_level,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Assess Terraform deployment risk.")
    parser.add_argument("--plan-json", required=True, help="Path to terraform show -json output")
    args = parser.parse_args()

    plan_path = Path(args.plan_json)
    if not plan_path.exists():
        raise FileNotFoundError(f"Plan file not found: {plan_path}")

    data = json.loads(plan_path.read_text(encoding="utf-8"))
    summary = assess_plan(data)
    print(json.dumps(summary, indent=2))

    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with open(github_output, "a", encoding="utf-8") as fh:
            fh.write(f"risk_level={summary['risk_level']}\n")


if __name__ == "__main__":
    main()
