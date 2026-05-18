# 📊 Smart Invoice Reimbursement & Benchmarking System

An enterprise-grade, human-in-the-loop platform designed to ingest, validate, benchmark, and register invoice expenses. The platform leverages two competing multimodal AI APIs—**Groq (Llama-4 Multimodal)** and **Gemini (Gemini-3.0 Flash preview)**—comparing their output accuracy, speed, and cost metrics in real time. It features a robust interactive conflict resolver to allow users to override discrepancies before saving to the master Excel ledger.

---

## 🏗️ Project Architecture

The following block diagram illustrates the core data pipeline, from raw document ingestion through multi-model extraction, merging, conflict resolution, validation guards, and database insertion:

```mermaid
graph TD
    A["User Uploads Invoice (PDF, JPG, PNG)"] --> B["Streamlit Frontend (app.py)"]
    B --> C["PDF Image Converter (pdf2image)"]
    C --> D["Page Images"]
    
    D --> E["Groq Extractor (Llama-4 Multimodal)"]
    D --> F["Gemini Extractor (Gemini-3 Flash)"]
    
    E --> G["Raw JSON + Telemetry (Latency, Cost, Tokens)"]
    F --> H["Raw JSON + Telemetry (Latency, Cost, Tokens)"]
    
    G --> I["Comparator Module (comparator.py)"]
    H --> I["Comparator Module (comparator.py)"]
    
    I --> J["System Merged Output"]
    I --> K["Conflicts (Different values set to Null)"]
    
    J --> L["Interactive Resolution Form (Tab 3)"]
    K --> L["Interactive Resolution Form (Tab 3)"]
    M["Sticky Reference Invoice Picture"] --> L["Interactive Resolution Form (Tab 3)"]
    
    L --> N["Validation Guards (Required, Date, GST, Duplicate Checks)"]
    N -->|Valid| O["Excel Writer (reimbursement_invoices.xlsx)"]
    N -->|Valid| P["Telemetry Logger (benchmark_report.csv)"]
    N -->|Invalid| Q["Show UI Red Error/Alert Block"]
```

---

## 🔄 Dynamic Request Sequence Flow

The diagram below details the sequence of transactions and functions triggered upon an invoice upload and during manual resolution:

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant UI as Streamlit UI (app.py)
    participant GE as Gemini Extractor
    participant GR as Groq Extractor
    participant COMP as Comparator (comparator.py)
    participant EXCEL as Excel Writer (excel_writer.py)
    
    User->>UI: Upload Invoice (PDF/Image)
    UI->>GE: Extract Content & Telemetry
    UI->>GR: Extract Content & Telemetry
    GE-->>UI: Raw JSON + Tokens/Latency/Cost
    GR-->>UI: Raw JSON + Tokens/Latency/Cost
    UI->>COMP: compare_outputs()
    COMP-->>UI: merged_data, conflicts
    UI->>User: Render side-by-side Invoice Image and Resolution widgets
    User->>UI: Select resolution choices & click Save
    UI->>EXCEL: append_invoice() (Validates required & checks duplicates)
    EXCEL-->>UI: Success Appended
    UI-->>User: Green Success Alert + Download Spreadsheet Button
```

---

## 💻 Technology Stack & Purpose Map

The following Mermaid diagram categorizes all standard tools, libraries, and frameworks utilized across this system, detailing the exact role each plays in the extraction, validation, and benchmarking pipeline:

```mermaid
graph TD
    subgraph Frontend & Visualizations ["Frontend & Visualizations"]
        Streamlit["Streamlit Framework"] -->|Purpose| UI["Multi-Tab Interactive Dashboard, Conflict Resolver, and File Ingestion"]
        Matplotlib["Matplotlib Library"] -->|Purpose| Charts["Generates Comparative Latency and Cost Bar Charts"]
    end

    subgraph Multimodal AI Engines ["Multimodal AI Engines"]
        GeminiAPI["Gemini API (google-generativeai)"] -->|Purpose| GeminiModel["Extracts invoice data & prompt/completion tokens using Gemini-3 Flash"]
        GroqAPI["Groq API (groq)"] -->|Purpose| GroqModel["Extracts invoice data & prompt/completion tokens using Llama-4 Multimodal"]
    end

    subgraph Data Ingestion & OCR Preprocessing ["Data Ingestion & OCR Preprocessing"]
        pdf2image["pdf2image Library"] -->|Purpose| PDFConvert["Splits multi-page PDFs into standalone page images"]
        Pillow["Pillow (PIL)"] -->|Purpose| ImageOps["Handles image standardizations and raw byte conversions"]
    end

    subgraph Database Registry & Validations ["Database Registry & Validations"]
        openpyxl["openpyxl Library"] -->|Purpose| ExcelDB["Appends rows, auto-indexes ID, and writes to reimbursement_invoices.xlsx"]
        ReModule["re (Regex Module)"] -->|Purpose| RegexMatch["Validates DD/MM/YYYY date forms and 15-character GSTINs"]
    end

    subgraph Operations & Config ["Operations & Config"]
        python-dotenv["python-dotenv Library"] -->|Purpose| DotenvVars["Manages secure API credential variables in .env"]
        CSVTime["csv & time Modules"] -->|Purpose| MetricsLog["Measures exact request latencies and records telemetry logs"]
    end
```

---

## ✨ Key Features

1. **Dual Multimodal AI Benchmarking**: Extract 13 key financial fields from scanned/clicked invoices simultaneously using **Groq** and **Gemini**.
2. **Real-Time Telemetry Tracking**: Logs and displays side-by-side model execution latencies, token counts (prompt, completion, total), confidence scores, and real API costs.
3. **Human-in-the-Loop Conflict Resolution**: Automatically identifies discordant extractions and renders interactive radio and custom-value input panels.
4. **Sticky Dual-Column Layout**: In the conflict resolution tab, a high-quality sticky image preview of page 1 of the invoice renders directly next to the fields form for easy visual confirmation.
5. **Strict Data Validation Guards**:
   * **Required Field Check**: Mandates values for Invoice Number, Vendor Name, Total Amount, and GST.
   * **Formatting Warnings**: Warns if dates are not `DD/MM/YYYY` or if GST numbers are not 15 alphanumeric characters.
   * **Duplicate Invoice Rejection**: Scans the Excel database and rejects entry attempts of already registered invoice numbers to prevent double-spending.
6. **Automatic CSV Database Repair**: If the telemetry benchmark logger is missing headers, it automatically prepends them without deleting your historical data rows.
7. **One-Click Exports**: Download the updated master Excel file (`reimbursement_invoices.xlsx`) instantly from your web browser.

---

## 📂 Folder Structure

```
ai_invoice_benchmarking_system/
├── app.py                      # Main Streamlit Dashboard Application
├── extractors/
│   ├── __init__.py
│   ├── gemini_extractor.py     # Gemini Multimodal OCR and Telemetry Client
│   └── groq_extractor.py       # Groq Multimodal OCR and Telemetry Client
├── prompts/
│   ├── __init__.py
│   └── extraction_prompt.py    # Structured LLM prompt for standardizing data
├── utils/
│   ├── __init__.py
│   ├── benchmark_engine.py     # CSV Telemetry recorder with auto-repair
│   ├── comparator.py           # Compares extractions and flags conflicts
│   ├── excel_writer.py         # Openpyxl module writing registry rows & duplicate checkers
│   ├── report_generator.py     # Matplotlib dashboard chart builder
│   └── validator.py            # Regex validators for Dates, GST, and Amounts
├── data/
│   ├── benchmark_report.csv    # Benchmark log registry
│   └── reimbursement_invoices.xlsx  # Master Excel database registry
├── logs/
│   └── invoice_log.txt         # Text activity audit trail
└── screenshots/
    └── latency_chart.png       # Generated benchmarking comparative chart
```

---

## ⚙️ Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.10+ installed on your computer.

### 2. Set Up a Virtual Environment
```bash
# Clone the repository and navigate inside
cd ai_invoice_benchmarking_system

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a file named `.env` in the root folder and add your API keys:
```env
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

---

## 🚀 Running the Application

Launch the Streamlit web server:
```bash
streamlit run app.py
```

Open your browser and navigate to **`http://localhost:8501`** to upload invoices and run live AI benchmarking!
