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


Q1. What are missing values and how do you handle them?
Answer:

Missing values are data fields where no value is available in a dataset. They may appear as blank cells, NULL values or NaN values.

How do we handle missing values?
1. Identify missing values.
2. Calculate how many missing values exist.
3. Understand why the values are missing.
4. Decide whether to remove or replace them.
5. Verify the dataset after handling them.
Example from my project:

I checked missing values in Excel using the COUNTBLANK() formula.
=COUNTBLANK(A2:A110528)


In Python:
import pandas as pddf = pd.read_csv("Medical_Appointment_Cleaned.csv")print(df.isnull().sum())



To remove missing values:
df.dropna(inplace=True)



To fill missing values:
df["age"] = df["age"].fillna(df["age"].median())



Remember: Missing values are empty or unavailable data. We identify them and decide whether to remove or replace them based on the situation.

Q2. How do you treat duplicate records?
Answer:

Duplicate records are rows that appear more than once in a dataset.

They can affect analysis because the same information may be counted multiple times.

How do we handle duplicates?
1. Identify duplicate records.
2. Check whether they are exact duplicates or legitimate repeated transactions.
3. Remove unnecessary duplicates.
4. Verify the dataset again.
Example from my project:

I used Excel's Data → Remove Duplicates feature and selected all 14 columns.

Excel reported that no duplicate values were found.

In Python:
# Check duplicate recordsprint(df.duplicated().sum())# Remove duplicate recordsdf.drop_duplicates(inplace=True)# Verifyprint(df.duplicated().sum())



Remember: Identify duplicates → Remove unnecessary duplicates → Verify.

Q3. What is the difference between dropna() and fillna() in Pandas?
Answer:

Both functions are used to handle missing values, but they work differently.
dropna()	fillna()
Removes missing values	Replaces missing values
Can remove rows or columns	Keeps the rows and fills empty cells
May reduce dataset size	Usually preserves dataset size
Used when missing records are unnecessary	Used when a reasonable replacement is available

Example:

Using dropna():
df.dropna(inplace=True)



Using fillna():
df["age"] = df["age"].fillna(df["age"].median())



Simple example:

Original data:
Name	Age
Ravi	22
Kumar	NaN
Ramesh	25

After dropna():
Name	Age
Ravi	22
Ramesh	25

After fillna(24):
Name	Age
Ravi	22
Kumar	24
Ramesh	25

Remember:
- dropna() = Remove missing values.
- fillna() = Fill missing values.

Q4. What is outlier treatment and why is it important?
Answer:

An outlier is a data value that is unusually high or low compared with other values in a dataset.

Outliers can affect statistical calculations and produce misleading analysis.

Example:

Suppose patient ages are:

20, 25, 30, 35, 40, 150

Here, 150 is an unusual age and should be investigated.

Common methods to identify outliers:
1. IQR (Interquartile Range).
2. Z-score.
3. Box plot.
4. Domain-based validation.
IQR formula:
\[
IQR = Q3-Q1
\]

Lower limit:
\[
Q1-1.5(IQR)
\]

Upper limit:
\[
Q3+1.5(IQR)
\]

Python example:
Q1 = df["age"].quantile(0.25)Q3 = df["age"].quantile(0.75)IQR = Q3 - Q1lower = Q1 - 1.5 * IQRupper = Q3 + 1.5 * IQRoutliers = df[    (df["age"] < lower) |    (df["age"] > upper)]print(outliers)



Connection to my project:

I identified an invalid age value of -1. Since a negative patient age is not valid, I converted it to a missing value rather than inventing a replacement.

Remember: Outlier treatment means identifying unusual values and deciding whether to correct, remove, retain or transform them.

Q5. Explain the process of standardizing data.
Answer:

Data standardization means making data consistent in format, spelling, capitalization and representation.

It helps avoid problems during analysis.

Example:

Suppose Gender contains:
Male
male
MALE
Female
female
FEMALE


We can standardize the values to:
Male
Female


Python:
df["gender"] = df["gender"].str.strip().str.title()



Other examples:
# Remove unwanted spacesdf["neighbourhood"] = df["neighbourhood"].str.strip()# Convert text to lowercasedf["gender"] = df["gender"].str.lower()# Standardize column namesdf.columns = df.columns.str.lower()



Connection to my project:

I standardized column names, corrected Hipertension to hypertension, and checked neighbourhood names for consistency.

Remember: Standardization means making similar data look and behave consistently.

Q6. How do you handle inconsistent data formats, such as date and time?
Answer:

Inconsistent data formats occur when the same type of information is represented differently.

For example:
29-04-2016
2016/04/29
2016-04-29


All three represent the same date but use different formats.

How do we handle them?
1. Identify the date columns.
2. Check their existing formats.
3. Convert them into a standard date format.
4. Check for invalid date values.
5. Verify the conversion.
Example from my project:

The dataset contained ScheduledDay and AppointmentDay columns.

In Excel, I used:
=DATEVALUE(LEFT(D2,10))


In Python:
df["scheduled_day"] = pd.to_datetime(    df["scheduled_day"],    errors="coerce",    utc=True)df["appointment_day"] = pd.to_datetime(    df["appointment_day"],    errors="coerce",    utc=True)



Remember: Identify the format → Convert into a standard format → Validate the result.

Q7. What are common data cleaning challenges?
Answer:

Common data cleaning challenges include:
Challenge	Explanation
Missing values	Empty or unavailable data
Duplicate records	Repeated rows
Inconsistent formats	Different date or text formats
Outliers	Unusually high or low values
Incorrect data types	Numbers stored as text
Inconsistent spelling	Different spellings of the same category
Invalid values	Values that violate real-world rules

Example from my project:

I worked with a medical appointment dataset containing patient details, appointment dates, ages and other categories.

I checked missing values, duplicate records, column names, date formats and invalid age values.

Remember: The main challenges are missing, duplicate, inconsistent, incorrect and invalid data.

Q8. How can you check data quality?
Answer:

Data quality means checking whether the dataset is accurate, complete, consistent, valid and reliable for analysis.

Important data quality checks:
1. Completeness – Check missing values.
2. Uniqueness – Check duplicate records.
3. Validity – Check whether values are valid.
4. Consistency – Check whether formats and categories are consistent.
5. Accuracy – Check whether values correctly represent the real-world information.
6. Data types – Check whether columns have the correct data types.
Python example:
# Dataset dimensionsprint(df.shape)# Column informationprint(df.info())# Missing valuesprint(df.isnull().sum())# Duplicate recordsprint(df.duplicated().sum())# Statistical summaryprint(df.describe())# Unique categoriesprint(df["gender"].unique())


