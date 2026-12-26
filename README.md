# SmartSpend AI — Personal Spending Insights Dashboard

A polished beginner-friendly machine-learning portfolio project built with Python.

## What it does
- Loads the included synthetic transaction data or a user's own CSV.
- Cleans dates and numeric amounts.
- Shows spending totals, monthly average, transaction count and largest category.
- Visualizes category shares and monthly spending.
- Uses **Linear Regression** (Scikit-learn) to estimate the next month's total from historical monthly totals.
- Lets users filter dates and download the filtered transactions.

## Tech stack
Python • Pandas • NumPy • Plotly • Streamlit • Scikit-learn

## Run it on Windows
1. Install Python 3.10 or newer.
2. Extract the ZIP file.
3. Open the extracted `SmartSpend_AI_Project` folder.
4. Click the folder address bar in File Explorer, type `cmd`, and press Enter.
5. Run:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   streamlit run app.py
   ```

6. Your browser should open the dashboard. If it does not, copy the local URL shown in the terminal (usually `http://localhost:8501`).

## CSV format for your own data
The CSV must contain these columns:

| date | category | amount_lkr |
|---|---|---:|
| 2026-01-04 | Food | 850 |
| 2026-01-06 | Transport | 300 |

An optional `description` column is also supported. Use sample data first. Never upload bank passwords, card numbers or other private credentials.

## Machine-learning explanation
The app groups transactions by month, converts the months into an ordered numeric sequence, and fits a Scikit-learn `LinearRegression` model. It predicts the next point in that trend. This is a simple learning demonstration, not a reliable financial forecast; unusual expenses and short histories can affect the result.

## Suggested GitHub repository description
A Python + machine-learning spending insights dashboard with interactive charts, CSV upload, data cleaning and a Linear Regression estimate.

## LinkedIn project description
Built SmartSpend AI, an interactive personal spending insights dashboard using Python, Pandas, Plotly, Streamlit and Scikit-learn. The app cleans transaction data, visualizes monthly and category-wise spending, and demonstrates Linear Regression to estimate the next month's spending. Includes synthetic sample data and CSV upload support.

## Important
The included transactions are fictional sample data. This project is for learning and portfolio demonstration, not financial advice.
