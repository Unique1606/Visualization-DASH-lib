# Visualization-DASH-Lib

Interactive Data Visualization Dashboard using Dash & Plotly

---

## 🧾 Overview

This project is a web-based data visualization tool built using **Dash** (by Plotly).  
It lets users upload dataset files (CSV or Excel), choose which columns to plot, and see interactive graphs in their browser.  
Useful for exploring data without writing code.

---

## 🔧 Features

- Upload `.csv` or `.xlsx` files from your computer  
- Automatically populate column dropdowns based on the uploaded file  
- Multiple chart types:  
  - Line chart  
  - Bar chart  
  - Scatter plot  
  - Box plot  
  - Histogram  
  - Heatmap (correlation matrix)  
  - Pie chart  
- Clean user interface with simple design and styling  
- Works locally in browser via a small web server  

---

## 🛠 Tech Stack

- **Python**  
- **Dash** (frontend + backend)  
- **Plotly** (charts & visuals)  
- **Pandas**, **NumPy** (data loading & manipulation)  

---

## 🚀 Getting Started

### Prerequisites

Make sure you have Python 3.x installed.

### Installation

1. Clone the repo  
   ```bash
   git clone https://github.com/Unique1606/Visualization-DASH-lib.git
   cd Visualization-DASH-lib
2. (Optional but recommended) Create a virtual environment

python -m venv venv
# On Windows
venv\Scripts\activate
# On Unix / MacOS
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt


> Running the App
python app.py


Then open your browser and go to:

http://127.0.0.1:8050/


Visualization-DASH-lib/
│
├── app.py                   # Main Dash application
├── requirements.txt         # Required Python libraries
├── README.md                # This file
└── assets/                  # (Optional) CSS, images, etc.


📌 Usage

Launch the app

Upload your dataset (CSV or Excel)

Select chart type from dropdown

Choose the columns for X-axis and Y-axis

View the resulting visual graph


✅ Minimal Requirements

Here are packages needed to run the app:

dash==2.18.2
dash-core-components==2.0.0
dash-html-components==2.0.0
dash-table==5.0.0
plotly==5.24.1
pandas==2.2.3
numpy==2.0.2
openpyxl==3.1.5   # for Excel support


VADDE RAVINDRA NATH
ravindraraghu556@gmail.com
ravindranathvadde16.netlify.app
