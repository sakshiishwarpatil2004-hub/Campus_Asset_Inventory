# Campus Asset and Laboratory Inventory System

A command-line inventory management system built in **Python 3.x** to track campus and laboratory equipment (such as laptops, projectors, routers, and lab kits), support issue and return workflows, enforce validation rules, and persist data in JSON[cite: 1].

---

## Problem Statement

Many academic departments track shared equipment on paper registers or ad-hoc sheets, leading to duplicate asset IDs, unclear availability (`available`, `issued`, `under_repair`, `retired`), missing borrower accountability, and accidental deletion of items that are currently issued out[cite: 1]. This application provides a structured, searchable register with input validation, lifecycle checks, and safe JSON persistence[cite: 1].

---

## Project Structure

```text
Campus_Asset_Inventory/
└── Campus_Asset_Inventory/
    ├── cli/
    │   ├── __init__.py
    │   └── menu.py
    ├── models/
    │   ├── __init__.py
    │   ├── asset.py
    │   └── transaction.py
    ├── services/
    │   ├── __init__.py
    │   └── asset_service.py
    ├── storage/
    │   ├── __init__.py
    │   └── json_storage.py
    ├── tests/
    │   ├── __init__.py
    │   └── test_assets.py
    ├── AI_Verification_Log.md
    ├── assets.json
    ├── main.py
    └── README.md
```
[cite: 1, 6]

---

## Features

- **Asset CRUD & Search:** Create, list, search, update, and delete assets using unique asset IDs[cite: 1].
- **Issued Asset Protection:** Prevents deletion of assets with `issued` status and explains why[cite: 1].
- **Issue & Return Workflows:** Records borrower details, issue dates, expected return dates, and return history[cite: 1].
- **Input & State Validation:** Rejects empty required fields, duplicate IDs, invalid dates, and unknown IDs with clear error messages[cite: 1].
- **Resilient JSON Persistence:** Creates a valid initial JSON file if missing and handles empty, malformed, or non-writable files without crashing[cite: 1].
- **AI Verification Log:** Tracks claim checks, primary documentation verification, and findings in `AI_Verification_Log.md`[cite: 1].

---

## Setup

1. Ensure **Python 3.x** (Python 3.10+ / 3.12 recommended) is installed:
   ```bash
   python3 --version
   ```
2. Navigate to the project directory containing `main.py`:
   ```bash
   cd Campus_Asset_Inventory/Campus_Asset_Inventory
   ```
3. No external packages or virtual environment installations are required.

---

## Run Command

Start the interactive CLI:
```bash
python3 main.py
```

Run the unit tests:
```bash
python3 -m unittest discover -s tests -v
```

---

## Dependencies

- **Python 3.x Standard Library** only (`dataclasses`, `datetime`, `json`, `os`, `pathlib`, `tempfile`, `unittest`).

---

## Storage Integrity, Security & Known Limitations

- **JSON Is Not Tamper-Proof:** Plain JSON files on disk can be edited by any user or process with write access. Realistic controls include restricted OS permissions, append-only audit logs, SHA-256 checksums/signatures, and regular backups[cite: 1].
- **Atomic File Updates:** Writing to a temporary file and replacing via `os.replace()` helps prevent half-written files on interruptions, though guarantees depend on the OS, filesystem, file locks, and permissions[cite: 1].
- **Single-Process CLI Scope:** Intended for single-user/local CLI operation with local JSON storage rather than concurrent multi-user writes or networked access control.
