# paste this entire block into app.py and save
import streamlit as st
import pandas as pd
import random
import datetime

st.set_page_config(page_title="AI Smart Billing", page_icon="🛒")
st.title("🛒 AI Smart Billing System with GST, Barcode & Recommendations")

# Simple product price DB (lowercase keys)
PRICES = {"apple":80, "banana":40, "milk":60, "bread":50, "butter":120, "eggs":70}

def gen_barcode():
    return str(random.randint(10**11, 10**12-1))

def calc_gst(amount):
    return amount * 0.18

def ai_discount(amount):
    if amount > 500:
        return amount * 0.10
    elif amount > 300:
        return amount * 0.07
    elif amount > 150:
        return amount * 0.05
    return 0.0

RECOMM_RULES = {
    "apple": ["banana", "milk"],
    "banana": ["apple", "bread"],
    "milk": ["bread", "eggs"],
    "bread": ["butter", "milk"],
    "eggs": ["bread", "butter"]
}

st.write("Enter items separated by commas (e.g. apple, banana, milk). You can include repeats.")

items_input = st.text_input("Purchased items:")
if st.button("Generate Bill"):
    if not items_input.strip():
        st.error("Please enter at least one item.")
    else:
        # normalize input -> list of lowercase stripped items
        items = [x.strip().lower() for x in items_input.split(",") if x.strip()]
        rows = []
        subtotal = 0.0
        for it in items:
            if it in PRICES:
                price = PRICES[it]
                barcode = gen_barcode()
                rows.append({"Item": it.title(), "Price": price, "Barcode": barcode})
                subtotal += price
            else:
                rows.append({"Item": it.title(), "Price": "Not Found", "Barcode": "-"})

        df = pd.DataFrame(rows)
        st.subheader("🧾 Bill Details")
        st.table(df)

        st.subheader("💰 Summary")
        st.write(f"Subtotal: ₹{subtotal:.2f}")
        gst = calc_gst(subtotal)
        st.write(f"GST (18%): ₹{gst:.2f}")
        total_with_gst = subtotal + gst
        discount_amt = ai_discount(total_with_gst)
        final_pay = total_with_gst - discount_amt
        if discount_amt > 0:
            st.success(f"AI Discount applied: ₹{discount_amt:.2f}")
        st.write(f"Final Amount to Pay: ₹{final_pay:.2f}")

        # Recommendations (people also bought)
        purchased_unique = sorted(set([x.lower() for x in items if x.lower() in PRICES]))
        recs = []
        for p in purchased_unique:
            if p in RECOMM_RULES:
                for r in RECOMM_RULES[p]:
                    if r not in purchased_unique:
                        recs.append(r.title())
        recs = list(dict.fromkeys(recs))  # preserve order, remove duplicates

        st.subheader("🤖 AI Recommendations")
        if recs:
            for r in recs:
                st.write("👉", r)
        else:
            st.info("No recommendations available for these items.")

        st.write("📅 ", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))







