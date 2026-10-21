from collections.abc import Iterable

from errors import ValidationError

MAX_TOTAL_WEIGHT = 100.0
TOLERANCE = 1e-9


def ensure_weight_fits(weights: Iterable[float], new_weight: float) -> None:
    """Raise ValidationError if the combined assessment weight exceeds 100."""
    if sum(weights) + new_weight > MAX_TOTAL_WEIGHT + TOLERANCE:
        raise ValidationError("total assessment weight must not exceed 100")
