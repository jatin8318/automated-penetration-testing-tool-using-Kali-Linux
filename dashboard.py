import streamlit as st
import os

st.title("🛡️ AutoPentest Tool")

target = st.text_input("Enter Target IP")

if st.button("Start Scan"):
    st.write("Scanning in progress...")
    
    os.system(f"python3 scanner.py <<< {target}")
    os.system("python3 report.py")

    st.success("Scan Completed!")

    with open("final_report.txt") as f:
        st.text(f.read())
