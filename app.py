import streamlit as st
import json
import os
DATA_FILE= "purchases.json"
def load_purchases():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return[]
def save_purchases(purchases):
    with open(DATA_FILE, "w")as f:
        json.dump(purchases, f)
st.set_page_config(page_title="Would past me approve?", page_icon=":money_with_wings:", layout="wide")
st.title(":money_with_wings: Would past me approve?")
st.write("Log a purchase and see what it could've become")
#keep a running list for interactions as streamlit forgets stuff unless we store it in session_state
if "purchases" not in st.session_state:
    st.session_state.purchases=load_purchases()
#time to take input :)

with st.container(border=True):
#creates a text box input field
    item=st.text_input("What did you buy?") 
    category = st.selectbox("Category", ["Food", "Subscription", "Impulse buy", "Shopping", "Other"])
#min_value stops the user to enter a negative value and step mean up/down arrows to move value by 1$
    price=st.number_input("How much did it cost in PKR", min_value=0.0, step=1.0) 

years=st.slider("if invested instead, so for how many years?", 1,30,10)
def show_stamp(text, color):
    st.markdown(
        f"""
        <div style="
            display: inline-block;
            border: 4px solid {color};
            color: {color};
            padding: 8px 20px;
            font-weight: bold;
            font-size: 22px;
            transform: rotate(-4deg);
            border-radius: 6px;
            letter-spacing: 2px;
            margin-top: 10px;
        ">
            {text}
        </div>
        """,
        unsafe_allow_html=True
    )
if st.button("Judge me"): 
    if not item or price<=0:
        st.write("Enter an item or price above 0")
    else:
        growth_rate= 0.07 #rough average stock market return
        future_value=price *(1+growth_rate)**years
        st.session_state.purchases.append({
            "item": item,
           "price": price,
           "future_value":future_value,
           "category":category
    })
        save_purchases(st.session_state.purchases)
        if price<10000:
            show_stamp("APPROVED", "#2D9D6F")   # green
        elif price<30000:
             show_stamp("QUESTIONABLE", "#E8A33D")  # amber
        else:
            show_stamp("DENIED", "#FF4D6D")   # raspberry
        st.write(item, " cost in pkr ", round(price,2), " invested for:", years,"could have been", round(future_value,2))
        


#running history
if st.session_state.purchases:
    st.divider()
    st.subheader("Your purchase history")
    total_spend=sum(p["price"] for p in st.session_state.purchases)
    total_future=sum(p["future_value"] for p in st.session_state.purchases)
    for p in st.session_state.purchases:
        st.write(p['item'], p['category'],round(p['price'],2), "could have been",round( p['future_value'],2))
    st.write("Total spent:", round(total_spend,2))
    st.write("Total future value:", round(total_future,2))
    st.bar_chart({"Spent": total_spend, "Could've been": total_future})
if st.button("Clear history"):
    st.session_state.purchases = []
    save_purchases(st.session_state.purchases)
    st.rerun()
