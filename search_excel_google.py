import pandas as pd
import subprocess
import time
import os
import sys

EXCEL_FILE = "data.xlsx" 
COLUMN = "keywords"

# Common Chrome paths
chrome_paths = [
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
]

# FIND CHROME
for path in chrome_paths:
    if os.path.exists(path):
        CHROME_PATH = path
        break
else:
    sys.exit()

# CHECK EXCEL FILE
if not os.path.exists(EXCEL_FILE):
    sys.exit()

# LOAD EXCEL FILE
try:
    df = pd.read_excel(EXCEL_FILE)
except Exception as e:
    sys.exit()

# CHECK COLUMN
if COLUMN not in df.columns:
    sys.exit()

keywords = df[COLUMN].dropna().tolist()

if not keywords:
    sys.exit()

# Ask user for wait time between searches
wait_seconds = int(input("Enter wait time between searches in seconds: "))

for keyword in keywords:
    url = f"https://www.google.com/search?q={keyword}"
    print("Searching:", keyword)
    try:
        subprocess.Popen([CHROME_PATH, url])
    except Exception as e:
        print("Failed to open Chrome:", e)
    
    time.sleep(wait_seconds)
