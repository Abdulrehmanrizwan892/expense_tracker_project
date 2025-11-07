import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import os

# -------------------- Page Config --------------------
st.set_page_config(page_title="💰 Expense Tracker", layout="centered")
st.title("💰 Expense Tracker")
st.write("Easily manage and visualize your daily expenses!")

# -------------------- Load Custom CSS --------------------
def load_css():
    if os.path.exists("style.css"):
        with open("style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -------------------- CSV File Setup --------------------
FILE_PATH = "expenses.csv"

if not os.path.exists(FILE_PATH):
    df = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])
    df.to_csv(FILE_PATH, index=False)

# -------------------- Main Function --------------------
def main():
    # Load existing data
    df = pd.read_csv(FILE_PATH)

    # Tabs
    tab1, tab2 = st.tabs(["➕ Add Expense", "📊 View Report"])

    # -------------------- Add Expense --------------------
    with tab1:
        st.subheader("Add a New Expense")

        date = st.date_input("Date", datetime.now())
        category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Other"])
        amount = st.number_input("Amount (PKR)", min_value=0.0, step=100.0)
        desc = st.text_input("Description (optional)")

        if st.button("💾 Save Expense"):
            new_data = pd.DataFrame({
                "Date": [date],
                "Category": [category],
                "Amount": [amount],
                "Description": [desc]
            })
            df = pd.concat([df, new_data], ignore_index=True)
            df.to_csv(FILE_PATH, index=False)
            st.success("✅ Expense added successfully!")

    # -------------------- View Report --------------------
    with tab2:
        st.subheader("Expense Report")

        if df.empty:
            st.info("No data found! Add your first expense.")
        else:
            st.dataframe(df)

            total = df["Amount"].sum()
            st.markdown(f"### 💵 Total Expense: *PKR {total:,.0f}*")

            fig = px.pie(df, values='Amount', names='Category', title="Expenses by Category", color_discrete_sequence=px.colors.sequential.Aggrnyl)
            st.plotly_chart(fig)

# -------------------- Run the App --------------------
if __name__ == "__main__":
    main()