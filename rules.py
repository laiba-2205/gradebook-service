from errors import ValidationError


def ensure_weight_fits(weights, new_weight):
    if sum(weights) + new_weight > 100 + 1e-9:
        raise ValidationError("total assessment weight must not exceed 100")
