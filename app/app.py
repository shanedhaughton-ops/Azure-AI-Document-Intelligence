
import streamlit as st

st.title("Azure AI Document Intelligence Demo")
st.write("Upload a document to extract key-value pairs using Azure AI Document Intelligence.")

uploaded = st.file_uploader("Upload PDF or Image", type=["pdf", "jpg", "png"])

if uploaded:
    st.success("Document uploaded successfully!")
    st.info("⚙️ This demo represents a simulated Azure AI extraction process for portfolio purposes.")
    st.write({
        "Document Type": "Invoice",
        "Vendor": "Contoso Ltd.",
        "Amount": "$1,250.00",
        "Invoice Date": "2024-10-05",
        "Confidence Score": "95%"
    })
