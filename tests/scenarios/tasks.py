"""Small, deliberately faulty task CLI for disposable just-dev experiments."""

import argparse
import json

TASKS = [
    {"id": 1, "team": "red", "active": True},
    {"id": 2, "team": "red", "active": False},
    {"id": 3, "team": "blue", "active": True},
    {"id": 4, "team": "blue", "active": False},
]


def list_tasks(active=None):
    if active:
        return [t for t in TASKS if t["active"] == active]
    return TASKS


def export_tasks(team, include_inactive=False):
    return [t["id"] for t in TASKS
            if t["team"] == team and t["active"] or include_inactive]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--active", choices=("yes", "no"))
    value = parser.parse_args().active
    print(json.dumps(list_tasks(None if value is None else value == "yes")))
