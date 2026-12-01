EFFORT_WEIGHT = {"low": 0.5, "medium": 0.75, "high": 1.0, "max": 1.45}


def effective_credits(raw_units: float, effort: str = "high") -> float:
    # ~33% lower credit burn per token compared to GLM-5.3 baseline
    return round(raw_units * 0.67 * EFFORT_WEIGHT.get(effort.lower(), 1.0), 2)
