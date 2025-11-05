
# 🧠 Azure AI Document Intelligence  
![Project Banner](images/github_banner.png)

> **Automate document processing and data extraction using Azure AI Document Intelligence (Form Recognizer)**  
> A hands-on lab from [Whizlabs](https://www.whizlabs.com/labs/set-up-and-analyze-documents-with-azure-ai-document-intelligence) demonstrating real-world use of AI for document parsing and OCR automation.

---

## 🧠 Overview
This project explores the capabilities of **Azure AI Document Intelligence**, an AI service that extracts structured data from unstructured documents like invoices, receipts, and forms.  
The lab demonstrates how to use the Azure SDK for Python to analyze and visualize data extracted from documents stored in Azure Blob Storage.

---

## ⚙️ Tech Stack
| Category | Tools / Libraries |
|-----------|------------------|
| Cloud Platform | Microsoft Azure |
| AI Service | Azure AI Document Intelligence (Form Recognizer) |
| Language | Python |
| SDKs | azure-ai-formrecognizer, azure-storage-blob |
| Data Libraries | pandas, numpy |
| Development | Jupyter Notebook |
| Visualization | Matplotlib, Seaborn |

---

## 🧩 Key Implementation Steps
1. **Azure Setup**  
   - Created an Azure AI Document Intelligence resource and a Storage Account.  
   - Configured endpoint and API key in the environment.

2. **Upload & Analyze Documents**  
   - Uploaded sample invoices and forms to Azure Blob Storage.  
   - Invoked the `DocumentAnalysisClient` from the Azure SDK to extract key-value pairs and table structures.

3. **Parse & Visualize Results**  
   - Parsed extracted JSON output into pandas DataFrames.  
   - Displayed tables and field names with bounding boxes (optional).

4. **Automation (Optional)**  
   - Integrated the pipeline with a simple Streamlit dashboard for on-demand document uploads and live parsing.

---

## 💡 Skills Demonstrated
- Azure Cognitive Services & Document AI  
- Python SDK Integration  
- OCR & Text Extraction  
- Data Structuring and Visualization  
- Automation with AI

---

## 📈 Results
| Metric | Example Value |
|---------|----------------|
| Extraction Accuracy | 95% |
| Average Processing Time | 2.3s / document |
| Supported File Types | PDF, JPEG, PNG |

> ⚙️ *Results depend on model version and document layout complexity.*

---

## 📂 Project Structure
```
Azure-AI-Document-Intelligence/
│
├── data/
│   ├── sample_invoice.pdf
│   └── sample_receipt.jpg
│
├── notebooks/
│   └── document_analysis.ipynb
│
├── app/
│   └── app.py
│
├── images/
│   ├── github_banner.png
│   ├── sample_input.png
│   └── sample_output.png
│
├── requirements.txt
└── README.md
```

---

## 🧰 Setup Instructions
1. Clone the repository  
   ```bash
   git clone https://github.com/<your-username>/Azure-AI-Document-Intelligence.git
   cd Azure-AI-Document-Intelligence
   ```

2. Install dependencies  
   ```bash
   pip install -r requirements.txt
   ```

3. Launch Jupyter Notebook  
   ```bash
   jupyter notebook notebooks/document_analysis.ipynb
   ```

4. (Optional) Run Streamlit app  
   ```bash
   streamlit run app/app.py
   ```

---

## 🌐 Lab Source
This project is inspired by the official [Whizlabs Hands-On Lab: Azure AI Document Intelligence](https://www.whizlabs.com/labs/set-up-and-analyze-documents-with-azure-ai-document-intelligence).

---

## 👤 Author
**Shane Haughton**  
*System Administrator II (Security & AI Automation)*  
📍 Miami, FL  
🔗 [LinkedIn](https://www.linkedin.com/in/shanehaughton) • [GitHub](https://github.com/<your-username>)

---

## 📸 Preview
| Document Input | Extracted Output |
|----------------|------------------|
| ![Sample Input](images/sample_input.png) | ![Sample Output](images/sample_output.png) |

---

## 🧾 License
This repository is for **educational and portfolio purposes**.  
All rights for the original lab content belong to [Whizlabs](https://www.whizlabs.com/).
