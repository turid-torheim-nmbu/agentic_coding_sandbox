import math


def clean_readings(values):
    """Remove missing entries from a list of sensor measurements."""
    return [float(v) for v in values if v is not None]


def detect_spikes(values, threshold=2.0):
    """Return indices of readings that exceed mean + threshold * std."""
    cleaned = clean_readings(values)
    mean = sum(cleaned) / len(cleaned)
    variance = sum((x - mean) ** 2 for x in cleaned) / len(cleaned)
    std = math.sqrt(variance)

    spikes = []
    for i, val in enumerate(cleaned):
        if (val - mean) / std > threshold:
            spikes.append(i)
    return spikes
