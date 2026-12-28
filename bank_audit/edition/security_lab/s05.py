def view(account):
    value = account["reference"]
    if not isinstance(value, str) or not value.isascii() or not value.isdigit() or len(value) != 10:
        raise ValueError("invalid identifier")
    return {"suffix":value[-4:]}

assert view({"reference":"1234567890","internal":"private"}) == {"suffix":"7890"}
