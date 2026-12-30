# 💼 Sales Commission Calculator

A simple bilingual sales commission calculator built with **Python** and **Streamlit**.

🌐 **[Open the Live Application](https://nefertiti.streamlit.app/)**

![Screenshot](graphics/scr.png)

The application calculates sales commissions based on individual receipts, total sales, and foreign customer sales.

## ✨ Features

- 🌍 **Bilingual interface:** English and Russian.
- 🧾 **Individual receipt calculations:** Calculates commission for each receipt.
- 🎯 **Sales target calculations:** Additional commission when total sales reach $600 or more.
- 💱 **Foreign sales commission:** Calculates a 3% commission on foreign sales.
- ⚡ **Automatic calculations:** Displays individual commissions, subtotals, and the final commission.

## 📊 Commission Rules

### Regular Sales

- Individual receipts have commission rates based on predefined sales thresholds.
- Reaching **$600** in total sales earns a **$15** commission.
- Every additional **$140** earns another **$3** commission.

### Foreign Sales

- Foreign sales earn a **3% commission** on the total amount.
- The result is rounded to the nearest whole dollar.

## 🛠️ Technologies

- Python
- Streamlit

## 📁 Project Structure

```text
sales-commission-calculator/
│
├── app.py
├── calculator.py
├── parse_receipts.py
├── requirements.txt
│
└── translations/
    ├── __init__.py
    ├── en.py
    └── ru.py
```

## 🚀 Installation and Usage

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/sales-commission-calculator.git
```

**2. Navigate to the project directory**

```bash
cd sales-commission-calculator
```

**3. Create and activate a virtual environment**

```bash
python -m venv .venv
source .venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the application**

```bash
streamlit run app.py
```

## ☁️ Deployment

The application is deployed using **[Streamlit Community Cloud](https://streamlit.io/cloud)**.

You can access it here:

👉 **[nefertiti.streamlit.app](https://nefertiti.streamlit.app/)**

To deploy your own instance, connect your GitHub repository to Streamlit Community Cloud, select `app.py` as the application entry point, and deploy.

---

**Built with Python and Streamlit.** 🐍
