def trim_strings(values) -> dict:
    if isinstance(values, dict):
        items = values.items()
    else:
        items = vars(values).items()
    for k, v in items:
        if isinstance(v, str):
            if isinstance(values, dict):
                values[k] = v.strip()
            else:
                setattr(values, k, v.strip())
    return values


def validate_past_date(value, field_name="Date"):
    from datetime import date
    if value >= date.today():
        raise ValueError(f"{field_name} must be in the past")
    return value


def validate_release_year(year: int | None):
    if year is not None and (year < 1888 or year > 2100):
        raise ValueError("Release year must be between 1888 and 2100")


def round_to_half(value: float) -> float:
    return round(value * 2) / 2
