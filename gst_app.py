import streamlit as st

# Title
st.title("GST Tax Calculator")

# Input fields
st.header("Enter Details")
amount = st.number_input("Enter Amount (₹)", min_value=0.0, format="%.2f")
gst_rate = st.selectbox("Select GST Rate (%)", [5, 12, 18, 28])

# Calculate
if st.button("Calculate GST"):
    gst_amount = amount * gst_rate / 100
    total = amount + gst_amount
    
    st.subheader("Results")
    st.write(f"Base Amount: ₹{amount:.2f}")
    st.write(f"GST @ {gst_rate}%: ₹{gst_amount:.2f}")
    st.write(f"Total Amount: ₹{total:.2f}")