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
