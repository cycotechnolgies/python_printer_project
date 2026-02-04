import win32print
import win32ui
import logging
import json

# -------------------------------
# Logging Configuration
# -------------------------------
logging.basicConfig(
    filename="printer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -------------------------------
# Load Configuration
# -------------------------------
def load_config():
    with open("config.json", "r") as file:
        return json.load(file)

# -------------------------------
# Print Function (A4 Portrait)
# -------------------------------
def print_invoice():
    try:
        config = load_config()

        # Select printer
        if config["printer_name"] == "DEFAULT":
            printer_name = win32print.GetDefaultPrinter()
        else:
            printer_name = config["printer_name"]

        logging.info(f"Using printer: {printer_name}")
        logging.info("Using page size: A4 Portrait")

        # Create printer device context
        printer_dc = win32ui.CreateDC()
        printer_dc.CreatePrinterDC(printer_name)

        # Create font
        font = win32ui.CreateFont({
            "name": config["font_name"],
            "height": config["font_size"],
            "weight": 700
        })
        printer_dc.SelectObject(font)

        # Start print job
        printer_dc.StartDoc("Hello World Print Job")
        printer_dc.StartPage()

        printer_dc.TextOut(
            config["x_position"],
            config["y_position"],
            "Hello World"
        )

        printer_dc.EndPage()
        printer_dc.EndDoc()
        printer_dc.DeleteDC()

        logging.info("Print job completed successfully")

    except Exception as e:
        logging.error("Print job failed", exc_info=True)
        print(f"Error: {e}")

# -------------------------------
# Application Entry Point
# -------------------------------
if __name__ == "__main__":
    print_invoice()
