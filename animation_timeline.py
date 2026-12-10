"""Validate a contiguous educational animation timeline in integer milliseconds."""
import argparse
import json
from pathlib import Path

def validate(plan):
    if not isinstance(plan, dict):
        raise ValueError("plan must be an object")
    duration = plan.get("duration_ms")
    shots = plan.get("shots")
    if type(duration) is not int or duration <= 0:
        raise ValueError("duration_ms must be a positive integer")
    if not isinstance(shots, list) or not shots:
        raise ValueError("shots must be a non-empty list")
    cursor = 0
    for i, shot in enumerate(shots, 1):
        if not isinstance(shot, dict):
            raise ValueError(f"shot {i}: expected object")
        start, end = shot.get("start_ms"), shot.get("end_ms")
        action = shot.get("action")
        if type(start) is not int or type(end) is not int or start != cursor or end <= start or end > duration:
            raise ValueError(f"shot {i}: invalid or non-contiguous timing")
        if not isinstance(action, str) or not action.strip():
            raise ValueError(f"shot {i}: action is required")
        cursor = end
    if cursor != duration:
        raise ValueError("shots must cover the full duration")
    return {"duration_ms": duration, "shot_count": len(shots)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        result = validate(json.loads(args.plan.read_text(encoding="utf-8")))
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Invalid plan: {exc}\n")
    print(json.dumps(result))

if __name__ == "__main__":
    main()
