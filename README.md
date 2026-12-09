# Expense Analytics Mini-Lab

## 1. Project Description
This project analyzes fictional college club expenses using Python, NumPy, Pandas, and Matplotlib.

## 2. Objectives
- Create and analyze expense records.
- Identify and remove duplicate transaction IDs.
- Handle missing expense amounts.
- Calculate category-wise expense totals.
- Generate a bar chart for visualization.

## 3. Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- VS Code

## 4. Data Cleaning
- Original records: 13
- Duplicate records removed: 1
- Missing amount values: 1
- Missing amount filled using the category-wise median.
- Final cleaned records: 12

## 5. Results

| Category | Total |
|---|---:|
| Printing | ₹3,250 |
| Refreshments | ₹2,250 |
| Travel | ₹2,800 |

**Grand Total: ₹8,300**

## 6. Generated Files
- `clean.csv` – Cleaned expense dataset.
- `category_totals.csv` – Category-wise expense totals.
- `category_totals.png` – Bar chart.
- `test_report.txt` – Testing results.

## 7. How to Run
1. Install dependencies using `pip install -r requirements.txt`.
2. Run `python expense_analysis.py`.
3. Run tests using `python -m unittest test_expense_analysis.py -v`.

## 8. Observations
Printing has the highest total expense, followed by Travel and Refreshments.

## 9. Limitations
- The dataset contains fictional expense records.
- The analysis uses a small dataset.
- Median imputation may not always represent the actual missing expense.

## 10. Data Provenance
All expense records were created artificially for educational purposes. No real financial or personal data was used.
