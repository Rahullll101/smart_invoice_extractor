# Smart Invoice Reimbursement Extractor

## Objective
This project automates the process of extracting data from invoices and appending it to an Excel file. It includes OCR, data validation, logging, and a user-friendly interface.

## Features
- OCR using Tesseract and EasyOCR
- Data validation and error handling
- Excel writing with auto-incremented IDs and timestamps
- Logging of all activities
- User interface for uploading and reviewing invoices

## Setup
1. Install Python 3.x.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the application:
   ```bash
   python main.py
   ```
2. Upload invoices via the UI.
3. Review and save extracted data to Excel.

## Folder Structure
```
smart_invoice_extractor/
├── app/
├── tests/
├── resources/
├── requirements.txt
├── README.md
├── main.py
```

## License
MIT License.