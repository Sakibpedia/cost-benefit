"""Analytics engine for Cost Benefit.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    flows = [float(v) for v in data["cashflows"]]
    rate = float(data.get("discount_rate", 0.05))
    npv = sum(v / (1 + rate) ** i for i, v in enumerate(flows))
    def value(r):
        return sum(v / (1 + r) ** i for i, v in enumerate(flows))
    lo, hi = -0.99, 10.0
    if value(lo) * value(hi) < 0:
        for _ in range(80):
            mid = (lo + hi) / 2
            if value(lo) * value(mid) <= 0:
                hi = mid
            else:
                lo = mid
        irr = (lo + hi) / 2
    else:
        irr = None
    cumulative = 0.0
    payback = None
    for i, v in enumerate(flows):
        cumulative += v
        if cumulative >= 0 and i > 0:
            payback = i
            break
    return {"npv": round(npv, 3), "irr": round(irr, 4) if irr is not None else None,
            "payback_year": payback, "discount_rate": rate}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    verdict = "accept" if result["npv"] > 0 else "reject"
    return f"AI analyst: {verdict} the project; NPV is {result['npv']} at {result['discount_rate']:.1%}."
