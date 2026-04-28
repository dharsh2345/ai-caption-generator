import streamlit as st
from generator import generator_captions

st.title("✍️ AI Social Media Caption Generator")
st.subheader("Generate Captions For Any Brand")

brand = st.text_input("Enter your Brand Name")
topic = st.text_input("Enter a Post Topic")
platform = st.selectbox("Platform", ["Instagram", "Facebook", "LinkedIn", "Twitter"])
tone = st.selectbox("Tone", ["Fun & Casual", "Professional", "Inspirational", "Promotional"])

if st.button("🚀 Generate Captions"):
    if brand and topic:
        with st.spinner("Generating captions..."):
            result = generator_captions(brand, topic, platform)
        st.success("✅ Here are your captions!")
        st.write(result)
    else:
        st.warning("⚠️ Please enter Brand Name and Topic!")