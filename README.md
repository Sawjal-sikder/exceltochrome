# Excel to Google Search Automation

This project allows you to automatically open Google Chrome and search a list of keywords stored in an Excel file (`data.xlsx`). The script reads keywords from an Excel column and opens a new Chrome tab for each keyword.

---

## Features

- Reads keywords from an Excel file (`data.xlsx`).
- Automatically detects Chrome installation on Windows.
- Opens Google search for each keyword in separate Chrome tabs.
- Works as a standalone EXE file using PyInstaller.

---

## Requirements

- Python 3.12 or higher
- Google Chrome installed
- Python packages:
  - `pandas`
  - `openpyxl`
- Windows OS

---

## Setup Instructions

1. **Clone or download the project** to your local machine.
2. Make sure your Excel file `data.xlsx` is in the **same folder** as the script.
3. The Excel file should have a column named `keywords` containing the search terms.

Example `data.xlsx`:

| keywords       |
|----------------|
| hello          |
| Hi             |
| startech       |
| Python         |

4. **Install required Python packages**:

```bash
py -3.12 -m pip install pandas openpyxl


5. **Build the EXE using PyInstaller:**:

```bash
"C:\Users\Sazal\AppData\Local\Programs\Python\Python312\Scripts\pyinstaller.exe" --onefile search_excel_google.py


6. **Run the EXE:**:

```bash
E:\project\exceltochrome\dist\search_excel_google.exe



