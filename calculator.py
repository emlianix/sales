from math import floor

# Constants
TARGET = 600
TARGET_COMM = 15
OFFER = 140
OFFER_COMM = 3
FOREIGN_RATE = 0.03
COMMISSION_TIERS = [
    (80, 0),
    (100, 1),
    (140, 2),
    (220, 3),
    (240, 4),
    (320, 5),
    (340, 6),
    (380, 7),
    (460, 8),
    (600, 9),
]


# Calculation of the commission for a single receipt
def calc_receipt_comm(receipt: int) -> int:
    for threshold, commission in COMMISSION_TIERS:
        if receipt < threshold:
            return commission

    return TARGET_COMM  # in case an individual receipt is >= 600


# Calculation of the sum of single receipts
def calc_total_receipt_comm(receipts: list[int]) -> int:
    total_comm = sum(calc_receipt_comm(receipt) for receipt in receipts)
    return total_comm


# Calculation of the commission for $600+
def calc_total_sales_comm(total_sum: int) -> tuple[int, int]:
    extra = total_sum - TARGET
    add_blocks = extra // OFFER
    total_comm = TARGET_COMM + add_blocks * OFFER_COMM
    return total_comm, add_blocks


# Calculation of the commission for foreigners: 3% of the amount, rounded
def calc_foreign_comm(total: int) -> int:
    foreign_comm = total * FOREIGN_RATE
    return floor(foreign_comm + 0.5)
