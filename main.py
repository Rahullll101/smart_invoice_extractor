from app.ocr import process_invoice
from app.validation import validate_data
from app.excel_writer import append_to_excel
from app.logging_handler import log_activity
from app.ui import start_ui

if __name__ == "__main__":
    # Start the user interface
    start_ui()