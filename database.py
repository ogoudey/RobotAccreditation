import json
import os
from typing import Dict, Any, List

REQUIRED_FIELDS = {
    "Robot class",
    "Robot name",
    "ID",
    "Software",
    "Trust form",
    "Maker",
    "Status",
    "How to interact",
}

OPTIONAL_FIELDS = {
    # examples — you control these
    "Serial number",
    "Firmware version",
    "Last updated",
    "Notes",
}

# -------------------------
# Low-level file utilities
# -------------------------

def load_db(path: str) -> Dict[str, Dict[str, Any]]:
    """Load the JSON database from disk (or return empty db)."""
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_db(path: str, db: Dict[str, Dict[str, Any]]) -> None:
    """Save the JSON database to disk."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2, ensure_ascii=False)


def validate_record(record: Dict[str, Any]) -> None:
    """
    Ensure the record has all required fields,
    allows optional fields,
    and rejects anything else.
    """
    record_fields = set(record.keys())

    missing = REQUIRED_FIELDS - record_fields
    allowed = REQUIRED_FIELDS | OPTIONAL_FIELDS
    unexpected = record_fields - allowed

    if missing:
        raise ValueError(f"Missing required fields: {missing}")

    if unexpected:
        raise ValueError(f"Unexpected fields: {unexpected}")


# -------------------------
# CRUD operations
# -------------------------

def add_robot(path: str, record: Dict[str, Any]) -> None:
    """
    Add a new robot record.
    Uses 'Robot name' as the unique key.
    """
    validate_record(record)
    db = load_db(path)

    key = record["ID"]
    if key in db:
        raise KeyError(f"Robot '{key}' already exists")

    db[key] = record
    save_db(path, db)


def get_robot(path: str, robot_id: str) -> Dict[str, Any]:
    """Retrieve a robot record by name."""
    db = load_db(path)
    if robot_id not in db:
        raise KeyError(f"Robot '{robot_id}' not found")
    return db[robot_id]


def update_robot(path: str, robot_name: str, updates: Dict[str, Any]) -> None:
    """
    Update specific fields of a robot record.
    """
    db = load_db(path)
    if robot_name not in db:
        raise KeyError(f"Robot '{robot_name}' not found")

    for key in updates:
        if key not in REQUIRED_FIELDS:
            raise ValueError(f"Invalid field: {key}")

    db[robot_name].update(updates)
    save_db(path, db)


def delete_robot(path: str, robot_name: str) -> None:
    """Delete a robot record."""
    db = load_db(path)
    if robot_name not in db:
        raise KeyError(f"Robot '{robot_name}' not found")

    del db[robot_name]
    save_db(path, db)


def list_robots(path: str) -> List[str]:
    """Return a list of robot names in the database."""
    db = load_db(path)
    return list(db.keys())
