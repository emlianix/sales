def parse_receipts(value):
    try:
        receipts = [int(x) for x in value.split()]
    except ValueError:
        return None

    return receipts
    