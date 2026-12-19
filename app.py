import streamlit as st
st.title('Electricity Bill Generator')
name = st.text_input('CUstomer Name')
units = st.number_input('Units Used',min_value=0)
if st.button('Bill Banao'):
    if units <=100:
        bill = units * 5
    elif units <=200:
            bill = (100 * 5) + (units - 100) * 7
    else:
        bill = (100 * 5) + (100 * 7) + (units - 200) * 10
    tax = bill * 5 / 100
    total = bill + tax
    st.success("Customer:" + name.title())
    st.write("Units:", units)
    st.write('Bill Amount:', bill)
    st.write('Tax (5%):', tax)
    st.subheader('TOTAL PAYABLE: ' + str(total) + "Rs")