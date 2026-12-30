import streamlit as st

from calculator import (
    TARGET,
    calc_foreign_comm,
    calc_receipt_comm,
    calc_total_receipt_comm,
    calc_total_sales_comm,
)
from parse_receipts import parse_receipts
from translations import en, ru

st.markdown(
    '''
    <style>
    /* Printed text */
    .stMarkdown p {
        font-size: 18px;
    }

    /* Text input fields */
    .stTextInput input {
        font-size: 17px;
    }

    /* Form submit button */
    .stFormSubmitButton button {
        min-height: 48px;
        font-size: 18px;
        font-weight: 600;
        border-radius: 10px;

        background-color: #2563EB;
        color: white;
        border: none;
    }

    .stFormSubmitButton button:hover {
        background-color: #1D4ED8;
        color: white;
    }

    /* Dropdown menu */
    .stSelectbox div[data-baseweb='select'] {
        font-size: 17px;
    }

    /* Checkbox labels */
    .stCheckbox label p {
        font-size: 17px;
    }
    </style>
    ''',
    unsafe_allow_html=True
)

# Language selection
LANGUAGES = {
    'English': en.TEXT,
    'Русский': ru.TEXT,
}

st.title('Sales Commission Calculator')

st.code(
    r'''
 /\_/\
( o.o )
 > ^ <
''',
    language=None
)

language = st.selectbox(
    'Language / Язык',
    options=LANGUAGES.keys(),
    index=1
)
text = LANGUAGES[language]

# Foreign commission option
foreign_enabled = st.checkbox(text['is_foreign'])

# Sales form
with st.form('sales_form'):
    receipts_input = st.text_input(
        f'🔅 {text['enter']}',
        key='regular_receipts'
    )
    foreign_input = ''
    if foreign_enabled:
        foreign_input = st.text_input(
            f'🔅 {text['enter']}',
            key='foreign_receipts'
        )

    submitted = st.form_submit_button(
        text['calc'],
        use_container_width=True
    )


# Process submitted receipts
if submitted:
    receipts = parse_receipts(receipts_input)
    receipts_f = parse_receipts(foreign_input) if foreign_enabled else []

    # Validate inputs
    if receipts is None or receipts_f is None:
        st.error(text['invalid'])
    else:
        total_comm = 0
        total_comm_f = 0

        # Regular commission
        if receipts:
            total_sum = sum(receipts)

            st.subheader(text['comm_title'])

            # Your commission calculations and output here
            add_blocks = 0
            if total_sum >= TARGET:
                total_comm, add_blocks = calc_total_sales_comm(total_sum)

            else:
                total_comm = calc_total_receipt_comm(receipts)

                for i, receipt in enumerate(receipts, start=1):
                    comm = calc_receipt_comm(receipt)

                    st.write(
                        f'{text['receipt']} {i}: '
                        f'${receipt} → {text['comm']} ${comm}'
                    )

                st.write(f'💲 **{text['need']} ${TARGET - total_sum} ❗**')

            # Financial metrics
            with st.container(border=True):
                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        text['total_am'],
                        f'${total_sum}'
                    )

                with col2:
                    if total_sum >= TARGET:
                        st.metric(
                            text['total_comm'],
                            f'${total_comm}',
                            f'$15 + $3 × {add_blocks}'
                        )
                    else:
                        st.metric(
                            text['total_comm'],
                            f'${total_comm}'
                        )

            progress = min(total_sum / TARGET, 1.0)
            with st.container(border=True):
                st.markdown(f'{text['progress']}: **{progress:.0%}**')
                st.progress(progress)

                if total_sum >= TARGET:
                    st.success(text['target_reached'])
                else:
                    st.caption(text['progress_message'].format(progress=progress))
                
        # Foreign commission
        if receipts_f:
            total_sum_f = sum(receipts_f)
            total_comm_f = calc_foreign_comm(total_sum_f)

            st.divider()
            st.subheader(text['comm_3'])

            st.write(f'💲 {text['total_am']} ${total_sum_f}')
            st.write(f'💲 {text['comm_3']} ${total_comm_f}')

        # Final commission
        st.divider()
        st.subheader(
            f'💲 {text['total']} '
            f'${total_comm + total_comm_f}'
        )

        st.divider()
        st.subheader('💰 ' * 3)
