# 📊 DataStart Interactive Dashboard

An intuitive, interactive web application built with **Streamlit**, **Pandas**, and **Plotly Express** for rapid exploratory data analysis (EDA), automated dataset summary metrics, interactive data cleaning, and dynamic visualizations.

---

## ✨ Features

- ⚙️ **CSV Dataset Upload & Session State Management**: Upload any CSV file and reset to original state anytime with a single click.
- 📊 **Key Metrics Banner**: Instantly view total rows, total columns, missing cells, and duplicate rows.
- 📋 **Data Overview**:
  - Interactive preview of raw dataset records.
  - Comprehensive descriptive summary statistics for numerical features.
- 🛠️ **Data Cleaning**:
  - Missing values summary table showing missing count and percentages.
  - Interactive cleaning options:
    - Drop missing rows
    - Fill with zero (`0`)
    - Fill numerical columns with mean or median
    - Fill with mode
    - Forward fill (`ffill`) & Backward fill (`bfill`)
    - Remove completely blank rows
- 📈 **Dynamic Visualizations**:
  - **Histograms** with rug margins for distribution inspection.
  - **Boxplots** for outlier detection.
  - **Line Charts** for sequence/trend analysis.
  - **Scatter Plots** with customizable X and Y axes to uncover feature correlations.

---

## 🛠️ Tech Stack

- **Python 3.9+**
- [Streamlit](https://streamlit.io/) - Web App Framework
- [Pandas](https://pandas.pydata.org/) - Data Manipulation & Analysis
- [Plotly Express](https://plotly.com/python/plotly-express/) - Interactive Graphics

---

## 🚀 Quick Start

### 1. Prerequisites

Ensure you have Python installed, along with `uv` (or `pip`).

### 2. Installation

Clone or navigate to the repository folder:

```bash
cd /Users/irfan/Documents/DataStart
```

Install the dependencies:

```bash
uv pip install -r requirements.txt
```

*(Or using standard `pip`: `pip install -r requirements.txt`)*

### 3. Run the App

Launch the Streamlit dashboard:

```bash
uv run streamlit run app.py
```

Or using standard Streamlit:

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`.

---

## 📂 Project Structure

```
DataStart/
├── app.py              # Main Streamlit application logic
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```
