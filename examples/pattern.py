#!/usr/bin/env python3
"""Normalize a Sherlock username hit into a flat record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"site":"example-social","username":"alice","url":"https://example-social.test/alice"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"site": data["site"], "handle": data.get("username", ""), "url": data.get("url", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
