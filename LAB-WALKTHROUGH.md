# 🔎 Lab Walkthrough — Azure AI Document Intelligence

This walkthrough mirrors the steps you’d follow in the Whizlabs lab to **set up, analyze, and visualize documents** using Azure AI Document Intelligence (formerly Form Recognizer). It’s written for your GitHub repo so reviewers can follow along without the lab portal.

---

## 1) Create Azure Resources
1. In the Azure Portal, create:
   - **Azure AI Document Intelligence** resource (keep the `Endpoint` and `Key`)
   - **Storage Account** (Blob Storage) with a **container** like `documents`.
2. In **Access keys** for the AI resource, copy **Key** and **Endpoint**.

> Store these locally as environment variables:
```bash
# PowerShell
$env:AZURE_DOCINTELLIGENCE_ENDPOINT="https://<your-resource>.cognitiveservices.azure.com/"
$env:AZURE_DOCINTELLIGENCE_KEY="<your-key>"
$env:AZURE_BLOB_CONNSTR="<your-storage-connection-string>"
```

---

## 2) Put Sample Documents in Blob
1. Create container (e.g., `invoices`) and upload a few **PDF/JPG/PNG** files.
2. Note the **blob URLs** if you want to analyze by URL.

---

## 3) Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 4) Analyze a Document (Quickstart)
Use the **prebuilt** model (e.g., `prebuilt-invoice`) or the **general** document model (`prebuilt-document`).

### Option A — Local file
```bash
python scripts/analyze.py --file data/sample_invoice.pdf --model prebuilt-invoice
```

### Option B — Blob URL
```bash
python scripts/analyze.py --url https://<storage-account>.blob.core.windows.net/invoices/invoice1.pdf --model prebuilt-invoice
```

Outputs: key-value pairs, tables, and content blocks printed to console, plus a JSON file in `outputs/`.

---

## 5) Explore in Notebook
Open:
```
notebooks/document_analysis.ipynb
```
Try both models:
- `prebuilt-document` for general docs
- `prebuilt-invoice` for invoices (line items, totals, vendor)

---

## 6) (Optional) Streamlit UI
```bash
streamlit run app/app.py
```
Use to demo uploads and show parsed results.

---

## 7) What to Screenshot for GitHub
- **Input**: crop of invoice/receipt text (`images/sample_input.png`)
- **Output**: table of extracted fields (`images/sample_output.png`)
- **Bonus**: Azure Portal resource overview and Blob container view

---

## Troubleshooting
- **403/401**: verify endpoint region and key; ensure you used the *Document Intelligence* key/endpoint.
- **Unsupported file**: confirm PDF/JPG/PNG and file size/scan quality.
- **No tables found**: try `prebuilt-document` first; then `prebuilt-invoice` for invoices.