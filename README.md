
# Laptop Price Scraping & Analysis

## Overview
A Python project that scrapes laptop data from a website and performs simple data analysis and visualization.

## Tools

- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib

## Features

- Scrapes laptop model, price, and description from a website
- Stores data in a Pandas DataFrame
- Sorts laptops by price (ascending)

- Calculates:
  - Average price
  - Highest price
  - Lowest price

- Displays the cheapest laptops
- Saves sorted data into an Excel file
- Creates a bar chart of the cheapest laptops

## Project Files

- laptops.py — main script (scraping, analysis, visualization)
- cheap_laptops_analysis.xlsx — exported sorted data file
- requirements.txt — required libraries
- README.md — project documentation

## How to Run
### Install dependencies

```bash
pip install -r requirements.txt
```

## Run the project

```bash
python laptops.py
```

## Purpose
this project is for learning purposes to practice Python web scraping and data analysis.