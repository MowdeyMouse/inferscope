"""SHA-256 identity for files and run configurations."""

import hashlib
import json
from pathlib import Path
from typing import Any


def sha256_file(path: Path) -> str:
    """Hex SHA-256 of a file, read in chunks so multi-GB weights don't fill RAM."""
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def canonical_json(config: dict[str, Any]) -> bytes:
    """One byte representation per config: sorted keys, no whitespace, UTF-8.

    NaN and Infinity are rejected because they are not valid JSON. Note that 1 and 1.0
    serialize differently, so they produce different run IDs.
    """
    text = json.dumps(
        config, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    )
    return text.encode("utf-8")


def run_id(config: dict[str, Any]) -> str:
    """First 12 hex characters of the SHA-256 of the canonical config."""
    return hashlib.sha256(canonical_json(config)).hexdigest()[:12]
