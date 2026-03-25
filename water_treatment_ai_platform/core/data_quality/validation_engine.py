def validate_input(data: dict) -> list[str]:
    errors = []

    for k, v in data.items():
        if v is None:
            errors.append(f"{k} is missing")

    return errors
