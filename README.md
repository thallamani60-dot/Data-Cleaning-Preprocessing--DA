# Task 1: Data Cleaning and Preprocessing

## Dataset
Medical Appointment No-Show dataset. The workflow uses the 14 original dataset columns.

## Project structure
- `dataset/`: cleaned CSV and Excel outputs. Place the original source workbook here as `Data_Cleaning_Project.xlsx` before running the script.
- `scripts/data_cleaning.py`: Pandas cleaning workflow.
- `documentation/Excel_Formulas.md`: Excel formulas and manual workflow.
- `documentation/cleaning_summary.csv`: generated cleaning summary.
- `screenshots/`: add screenshots of your own Excel/Python work here.

## Run the Python script
1. Install dependencies: `pip install pandas openpyxl`
2. Put the original workbook at `dataset/Data_Cleaning_Project.xlsx`.
3. From the project root, run: `python scripts/data_cleaning.py`

## Cleaning workflow
1. Inspect rows, columns, data types, missing values and duplicates.
2. Keep the 14 source columns and exclude spreadsheet helper columns.
3. Rename columns to lowercase snake_case and correct known source labels.
4. Remove exact duplicate records.
5. Trim and standardize categorical text.
6. Convert scheduled and appointment timestamps to datetime.
7. Preserve patient and appointment IDs as identifiers.
8. Convert numeric fields and flag impossible negative ages.
9. Export cleaned CSV/Excel files and a cleaning summary.

## Data-quality note
A negative age is not a valid age. The script changes negative age values to missing rather than guessing a replacement. Review the affected record and document any decision to impute or exclude it.

## Submission reminder
Add screenshots of your own process and confirm all outputs before submitting to GitHub. Do not publish raw patient identifiers unless the dataset licence and your submission rules permit it.
