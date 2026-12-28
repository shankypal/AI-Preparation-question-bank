def validate(rows):
    errors = []
    for i, value in enumerate(rows):
        if type(value) is not int or value < 0:
            errors.append(ValueError(f"row {i}"))
    if errors:
        raise ExceptionGroup("invalid batch", errors)

try:
    validate([4, -1, False, 2])
except* ValueError as group:
    print(len(group.exceptions), "invalid rows")
