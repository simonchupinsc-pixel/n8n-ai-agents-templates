#!/usr/bin/env python3
"""Validate the n8n workflow templates published in this repository."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ALLOWED_EMAIL_DOMAINS = {"exemple.fr", "example.com", "example.org"}


def workflow_files() -> list[Path]:
    """Return JSON workflows, including accidental extensionless copies."""
    files: list[Path] = []
    for path in sorted(ROOT.iterdir()):
        if not path.is_file() or path.name in {"README.md", "LICENSE"}:
            continue
        if path.suffix == ".json":
            files.append(path)
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            continue
        files.append(path)
    return files


def main() -> int:
    errors: list[str] = []
    hashes: dict[str, Path] = {}
    files = workflow_files()

    if not files:
        errors.append("No workflow JSON files found.")

    for path in files:
        relative = path.relative_to(ROOT)
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest in hashes:
            errors.append(
                f"{relative}: duplicate of {hashes[digest].relative_to(ROOT)}"
            )
        else:
            hashes[digest] = path

        if path.suffix != ".json":
            errors.append(f"{relative}: workflow files must use the .json extension")

        try:
            workflow = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"{relative}: invalid JSON ({exc})")
            continue

        if not isinstance(workflow, dict):
            errors.append(f"{relative}: top-level JSON value must be an object")
            continue
        if not workflow.get("name"):
            errors.append(f"{relative}: missing workflow name")
        if not isinstance(workflow.get("nodes"), list) or not workflow["nodes"]:
            errors.append(f"{relative}: missing workflow nodes")
        if not isinstance(workflow.get("connections"), dict):
            errors.append(f"{relative}: missing workflow connections")
        meta = workflow.get("meta") or {}
        if isinstance(meta, dict) and meta.get("instanceId"):
            errors.append(f"{relative}: contains an n8n instance ID")

        for node in workflow.get("nodes", []):
            if not isinstance(node, dict):
                continue
            credentials = node.get("credentials") or {}
            if not isinstance(credentials, dict):
                continue
            for credential_type, credential in credentials.items():
                if isinstance(credential, dict) and credential.get("id"):
                    errors.append(
                        f"{relative}: node {node.get('name', '<unnamed>')!r} "
                        f"contains a real {credential_type} credential ID"
                    )

        text = raw.decode("utf-8", errors="ignore")
        for email in sorted(set(EMAIL_RE.findall(text))):
            domain = email.rsplit("@", 1)[-1].lower()
            if domain not in ALLOWED_EMAIL_DOMAINS:
                errors.append(f"{relative}: non-example email address found: {email}")

    if errors:
        print("Workflow validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(files)} workflow templates successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
