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


# Program menu
def start_app():
    print()
    print(' /\\_/\\  ', '( o.o )', ' > ^ < ', sep='\n')
    print()


# 🔶 Check if receipts input is correct
def get_receipts() -> list[int]:
    while True:
        try:
            receipts = [int(x) for x in input(
                "🔅 Enter the receipt amounts, separated by spaces: ").split()]
        except ValueError:
            print("Invalid amount!")
            continue
        
        if not receipts:
            print("Empty input!")
            continue
        
        if any(x <= 0 for x in receipts):
            print("Receipt cannot be 0 or negative!")
            continue
        
        return receipts


# 🔶 Calculation of the commission for $600+
def calc_total_sales_comm(total_sum: int) -> tuple[int, int]:
    extra = total_sum - TARGET
    add_blocks = extra // OFFER
    total_comm = TARGET_COMM + add_blocks * OFFER_COMM
    return total_comm, add_blocks


# 🔶 Calculation of the commission for a single receipt
def calc_receipt_comm(receipt: int) -> int:
    for threshold, commission in COMMISSION_TIERS:
        if receipt < threshold:
            return commission

    return TARGET_COMM  # in case an individual receipt is >= 600

# 🔶 Calculation of the sum of single receipts
def calc_total_receipt_comm(receipts: list[int]) -> int:
    total_comm = 0

    for receipt in receipts:
        total_comm += calc_receipt_comm(receipt)

    return total_comm


# 🔶 Calculation of the commission for foreigners: 3% of the amount, rounded
def calc_foreign_comm(total: int) -> int:
    foreign_comm = total * FOREIGN_RATE
    return floor(foreign_comm + 0.5)

# 🔶 Single receipts result output
def display_receipt_comm(receipts: list[int], total_comm: int, total_sum: int) -> int:
    print()
    
    for i, receipt in enumerate(receipts, start=1):
        comm = calc_receipt_comm(receipt)
        print(f"Receipt {i}: {receipt} → commission ${comm}")

    print(f"\n💲 Total amount: ${total_sum}")
    print(f"💲 Total commission: ${total_comm}")
    return total_comm
    

# 🔶 Main Program
def main():
    start_app()
    receipts = get_receipts()
    total_sum = sum(receipts)
    total_comm = 0

    # Apply the general rule: >= 600
    if total_sum >= TARGET:
        total_comm, add_blocks = calc_total_sales_comm(total_sum)
        print(f"💲 Total amount: ${total_sum}")
        print(f"💲 Total commission: $15 + $3 x {add_blocks} → ${total_comm}")
    # Calculate the commission separately for each receipt
    else:
        total_comm = calc_total_receipt_comm(receipts)
        display_receipt_comm(receipts, total_comm, total_sum)
        
    # Foreigners
    print()
    while True:
        foreign = input("🔅 Is there a commission for foreigners? y/n ").strip().lower()
        if foreign not in ("y", "n"):
            print("Invalid input!")
            continue
        break
    
    total_comm_f = 0
    if foreign == "y":
        print()
        receipts_f = get_receipts()
        total_sum_f = sum(receipts_f)
        total_comm_f = calc_foreign_comm(total_sum_f)
        print()
        print(f"💲 Total amount: ${total_sum_f}")
        print(f"💲 Commission (3% of the amount): ${total_comm_f}")

    if total_comm > 0 and total_comm_f > 0:
        print()
        print(f"💲 Total: ${total_comm + total_comm_f}")

    print()
    print(" 💰" * 3)


# Entry point
if __name__ == "__main__":
    main()
