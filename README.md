# US Bikeshare Data Explorer

An interactive Python terminal application that analyses bikeshare usage data for
**Chicago**, **New York City**, and **Washington, DC** using data from the first
six months of 2017.

---

## Project Overview

This project was completed as part of the **Udacity Programming for Data Science
with Python** nanodegree. It demonstrates core Python data-analysis skills:
filtering a dataset, computing descriptive statistics, and building an interactive
command-line interface.

---

## Files

| File | Description |
|------|-------------|
| `bikeshare.py` | Main Python script – run this to start the program |
| `chicago.csv` | Bikeshare data for Chicago *(not tracked – see `.gitignore`)* |
| `new_york_city.csv` | Bikeshare data for New York City *(not tracked)* |
| `washington.csv` | Bikeshare data for Washington DC *(not tracked)* |
| `.gitignore` | Excludes large CSV data files from version control |

---

## Requirements

- Python 3.6+
- pandas
- numpy

Install dependencies (if needed):

```bash
pip install pandas numpy
```

---

## How to Run

```bash
python bikeshare.py
```

The program will guide you through three prompts:

1. **City** – `chicago` / `new york city` / `washington`
2. **Filter type** – `month` / `day` / `none`
3. **Month or Day** – depends on your choice above

All inputs are **case-insensitive** and the program handles invalid entries
gracefully (no crashes).

---

## Statistics Displayed

| # | Section | Details |
|---|---------|---------|
| 1 | **Time of Travel** | Most common month, day of week, and start hour |
| 2 | **Stations & Trips** | Most popular start station, end station, and full trip |
| 3 | **Trip Duration** | Total and average travel time |
| 4 | **User Info** | User types, gender counts, birth year stats *(NYC & Chicago only)* |

After the statistics, the program offers to display **5 rows of raw data at a time**
until you choose to stop.

---

## Example Session

```
==================================================
  Welcome! Let's explore US Bikeshare Data.
==================================================

Which city would you like to explore?
  Options: chicago  /  new york city  /  washington
> chicago

How would you like to filter the data?
  Options: month  /  day  /  none
> month

Which month?
  Options: january / february / march / april / may / june
> march

--------------------------------------------------
  City   : Chicago
  Month  : March
  Day    : All
--------------------------------------------------

[1] Most Frequent Times of Travel
...
```

---

## Project Structure

```
├── bikeshare.py        ← main script
├── README.md           ← this file
├── .gitignore          ← excludes CSV files
├── chicago.csv         ← (not tracked)
├── new_york_city.csv   ← (not tracked)
└── washington.csv      ← (not tracked)
```

---

## Author

Project submitted for Udacity – Programming for Data Science with Python Nanodegree.
