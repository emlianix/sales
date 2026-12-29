from math import floor

from translations import en, ru

LANGUAGES = {
    '1': en.TEXT,
    '2': ru.TEXT,
}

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
def select_language():
    print()
    print(' /\\_/\\  ', '( o.o )', ' > ^ < ', sep='\n')
    print()
    print('1. English')
    print('2. Русский')

    while True:
        choice = input('Select language / Выберите язык: ').strip()
        if choice in LANGUAGES:
            return LANGUAGES[choice]
        print('Invalid choice / Неверный выбор!')


# Check if receipts input is correct
def get_receipts(text: dict) -> list[int]:
    while True:
        try:
            receipts = [int(x) for x in input(
                f'🔅 {text['enter']} ').split()]
        except ValueError:
            print(text['invalid'])
            continue
        
        if not receipts:
            print(text['empty'])
            continue
        
        if any(x <= 0 for x in receipts):
            print(text['zero'])
            continue
        
        return receipts


# Calculation of the commission for a single receipt
def calc_receipt_comm(receipt: int) -> int:
    for threshold, commission in COMMISSION_TIERS:
        if receipt < threshold:
            return commission

    return TARGET_COMM  # in case an individual receipt is >= 600


# Calculation of the sum of single receipts
def calc_total_receipt_comm(receipts: list[int]) -> int:
    return sum(calc_receipt_comm(receipt) for receipt in receipts)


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

# Single receipts result output
def display_receipt_comm(
    receipts: list[int],
    total_comm: int,
    total_sum: int,
    text: dict
) -> int:
    print()
    for i, receipt in enumerate(receipts, start=1):
        comm = calc_receipt_comm(receipt)
        print(f'{text['receipt']} {i}: {receipt} → {text['commission']} ${comm}')

    print(f'\n💲 {text['total_am']} ${total_sum}')
    print(f'💲 {text['total_com']} ${total_comm}')
    return total_comm
    

# Main Program
def main():
    text = select_language()
    receipts = get_receipts(text)
    total_sum = sum(receipts)

    # Apply the general rule: >= 600
    if total_sum >= TARGET:
        total_comm, add_blocks = calc_total_sales_comm(total_sum)
        print(f'💲 {text['total_am']} ${total_sum}')
        print(f'💲 {text['total_com']} $15 + $3 x {add_blocks} → ${total_comm}')
    # Calculate the commission separately for each receipt
    else:
        total_comm = calc_total_receipt_comm(receipts)
        display_receipt_comm(receipts, total_comm, total_sum, text)
        
    # Foreigners
    print()
    while True:
        foreign = input(f'🔅 {text['is_foreign']} ').strip().lower()
        if foreign not in ('y', 'n'):
            print(text['invalid_in'])
            continue
        break
    
    total_comm_f = 0
    if foreign == 'y':
        print()
        receipts_f = get_receipts(text)
        total_sum_f = sum(receipts_f)
        total_comm_f = calc_foreign_comm(total_sum_f)
        print()
        print(f'💲 {text['total_am']} ${total_sum_f}')
        print(f'💲 {text['commission_3']} ${total_comm_f}')

    if total_comm > 0 and total_comm_f > 0:
        print()
        print(f'💲 {text['total']} ${total_comm + total_comm_f}')

    print()
    print(' 💰' * 3)


# Entry point
if __name__ == '__main__':
    main()
