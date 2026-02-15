import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

FILE = "purchase.xlsx"

# Load data
def load_data():
    try:
        return pd.read_excel(FILE)
    except:
        return pd.DataFrame(columns=["Date","Item","Quantity","Price","Source","Notes"])

def save_data(df):
    df.to_excel(FILE, index=False)

df = load_data()

st.title("Grocery Purchase Tracker")

# ---- Add Purchase Form ----
st.subheader("Add Purchase")

with st.form("purchase_form"):
    purchase_date = st.date_input("Date", value=date.today())
    item = st.text_input("Item")
    quantity = st.text_input("Quantity")
    price = st.number_input("Price", min_value=0.0)
    source = st.selectbox("Source", ["Amazon","Flipkart","Myntra","Local Shop","Other"])
    notes = st.text_input("Notes")

    submitted = st.form_submit_button("Save")

    if submitted:
        new_row = {
            "Date": purchase_date,
            "Item": item,
            "Quantity": quantity,
            "Price": price,
            "Source": source,
            "Notes": notes
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        save_data(df)
        st.success("Saved successfully")

# ---- Timeline Graph ----
st.subheader("Purchase Timeline")

if not df.empty:
    items = df["Item"].unique()
    
    for item in items:
        item_data = df[df["Item"] == item]
        fig = px.scatter(
            item_data,
            x="Date",
            y="Price",
            title=f"Price Timeline - {item}",
            hover_data=["Quantity","Source","Notes"],
            trendline="lowess"
        )
        fig.update_traces(marker=dict(size=8))
        st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No data yet")
