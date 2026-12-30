from calculator import (
    TARGET,
    calc_foreign_comm,
    calc_receipt_comm,
    calc_total_receipt_comm,
    calc_total_sales_comm,
)
from parse_receipts import parse_receipts
from translations import en, ru

LANGUAGES = {
    '1': en.TEXT,
    '2': ru.TEXT,
}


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
        print(f'{text['receipt']} {i}: {receipt} → {text['comm']} ${comm}')

    print(f'\n💲 {text['total_am']} ${total_sum}')
    print(f'💲 {text['total_comm']} ${total_comm}')
    print(f'💲 {text['need']} ${TARGET - total_sum} ❗')
    return total_comm
    

# Main Program
def main():
    text = select_language()
    print()
    receipts_input = input(f'🔅 {text['enter']} ')
    receipts = parse_receipts(receipts_input)

    if receipts is None:
        print(text['invalid'])
        return

    total_sum = sum(receipts)

    # Apply the general rule: >= 600
    if total_sum >= TARGET:
        total_comm, add_blocks = calc_total_sales_comm(total_sum)
        print(f'💲 {text['total_am']} ${total_sum}')
        print(f'💲 {text['total_comm']} $15 + $3 x {add_blocks} → ${total_comm}')
    # Calculate the commission separately for each receipt
    else:
        total_comm = calc_total_receipt_comm(receipts)
        display_receipt_comm(receipts, total_comm, total_sum, text)
        
    # Foreigners
    print()
    while True:
        foreign = input(f'🔅 {text['is_foreign']} y/n ').strip().lower()
        if foreign not in ('y', 'n'):
            print(text['invalid_in'])
            continue
        break
    
    total_comm_f = 0
    if foreign == 'y':
        print()
        foreign_input = input(f'🔅 {text['enter']} ')
        receipts_f = parse_receipts(foreign_input)

        if receipts_f is None:
            print(text['invalid'])
            return

        total_sum_f = sum(receipts_f)
        total_comm_f = calc_foreign_comm(total_sum_f)

        print()
        print(f'💲 {text['total_am']} ${total_sum_f}')
        print(f'💲 {text['comm_3']} ${total_comm_f}')

    # Final commission
    if total_comm or total_comm_f:
        print()
        print(f'💲 {text['total']} ${total_comm + total_comm_f}')

    print()
    print('💰 ' * 3)


# Entry point
if __name__ == '__main__':
    main()
