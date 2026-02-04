# Hello World Printer (Python)

A simple Python project to print **"Hello World"** on a **physical printer** using **A4 portrait**. The project is configurable via `config.json` and logs all print jobs.

---

## Features

* Prints "Hello World" to any Windows printer
* Configurable font, size, and text position
* Uses A4 portrait page size (default)
* Logs print job details to `printer.log`
* No admin privileges required

---

## Requirements

* **Windows 10/11**
* **Python 3.6+**
* **pywin32** library

---

## Setup

1. **Install Python**
   Download and install from [python.org](https://www.python.org/downloads/). Make sure to **add Python to PATH**.

2. **Install pywin32 globally**
   Open Command Prompt or PowerShell and run:

   ```bash
   pip install pywin32
   ```

3. **Download Project Files**
   Ensure the following files exist in the same folder:

   * `print_hello.py`
   * `config.json`

---

## Configuration (`config.json`)

```json
{
  "printer_name": "DEFAULT",
  "font_name": "Arial",
  "font_size": 40,
  "x_position": 100,
  "y_position": 100
}
```

* `printer_name`: Use `"DEFAULT"` to print to your system default printer.
* `font_name`: Font for the printed text.
* `font_size`: Font height in pixels.
* `x_position` / `y_position`: Text starting coordinates (in pixels).

---

## Running the Script

1. Open **Command Prompt** or **PowerShell**.
2. Navigate to your project folder:

```bash
cd C:\path\to\python_printer_project
```

3. Run the script:

```bash
python print_hello.py
```

4. Check `printer.log` for job status.
