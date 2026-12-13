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


Q1. What are missing values in a dataset, and how do you handle them?
Interview-ready answer:

"Missing values are empty or unavailable values in a dataset. They can occur due to data entry errors, incomplete information or data collection problems.

First, I identify missing values using Excel's COUNTBLANK() formula or Pandas' isnull().sum() function. Then I decide how to handle them based on the data. I can remove records using dropna() or replace missing values using fillna() with an appropriate value, such as the mean, median or mode.

In my Medical Appointment No-Show project, I used Excel to check missing values across the dataset before performing data cleaning."

Important points to remember:
1. Identify missing values.
2. Analyze why they are missing.
3. Remove or replace them appropriately.
4. Verify the cleaned dataset.
Interview tip
 Don't say you always delete missing values. Explain that the treatment depends on the dataset and column.

Q2. How do you treat duplicate records in a dataset?
Interview-ready answer:

"Duplicate records are rows that contain repeated information in a dataset. They can affect analysis by counting the same record more than once.

First, I identify duplicate records using Excel's Remove Duplicates feature or Pandas' duplicated() function. Then I check whether the records are exact duplicates or legitimate repeated entries. If they are unnecessary duplicates, I remove them using drop_duplicates().

In my Medical Appointment No-Show project, I used Excel's Data → Remove Duplicates option and selected all 14 columns. Excel reported that no duplicate records were found."
python code :
Check duplicates
print(df.duplicated().sum())

Remove duplicates
df.drop_duplicates(inplace=True)

 Verify again
print(df.duplicated().sum())

Q3. What is the difference between dropna() and fillna() in Pandas?
Interview-ready answer:

"dropna() and fillna() are Pandas functions used to handle missing values.
- dropna() removes rows or columns containing missing values.
- fillna() replaces missing values with a suitable value, such as mean, median, mode or a fixed value.
For example, if a dataset has missing age values, I can use dropna() to remove those records or fillna() to replace missing ages with the median.

The choice depends on the amount of missing data and the importance of the column."

Python example:
 Remove missing valuesdf.dropna()# Fill missing ages with mediandf["age"] = df["age"].fillna(df["age"].median())

Q4. What is outlier treatment and why is it important?
Interview-ready answer:

"An outlier is a value that is unusually high or low compared to other values in a dataset.

Outlier treatment is the process of identifying and handling these unusual values. It is important because outliers can affect statistical calculations and lead to incorrect analysis.

We can identify outliers using methods such as IQR, Z-score and box plots. After identifying them, we investigate whether they are genuine values or data entry errors. Depending on the situation, we can correct, remove, retain or transform them.

In my Medical Appointment No-Show project, I identified an invalid age value of -1 and converted it into a missing value instead of assuming a replacement age."

Python example:
Q1 = df["age"].quantile(0.25)
Q3 = df["age"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
print(df[(df["age"] < lower) | (df["age"] > upper)])

Q5. Explain the process of standardizing data.
Interview-ready answer:

"Data standardization is the process of making data consistent in terms of spelling, capitalization, naming conventions and formats.

First, I identify inconsistent values. Then I correct spelling mistakes, remove unnecessary spaces, standardize text formats and make column names consistent.

For example, values like Male, male and MALE can be standardized into Male.

In my Medical Appointment No-Show project, I standardized column names, corrected the spelling of Hipertension to hypertension, and checked neighbourhood names for consistency."

Python example:
 Remove extra spaces
df["gender"] = df["gender"].str.strip()
Standardize capitalization
df["gender"] = df["gender"].str.title()
Standardize column names
df.columns = df.columns.str.lower()

Q6. How do you handle inconsistent data formats, such as date and time?
Interview-ready answer:

"Inconsistent data formats occur when the same type of information is stored in different formats.

First, I identify the columns with inconsistent formats. Then I convert them into a standard format and check whether the converted values are valid.

For example, dates may be stored as 29-04-2016, 2016/04/29 or 2016-04-29. We can convert them into one standard date format using Pandas to_datetime().

In my Medical Appointment No-Show project, I worked with the ScheduledDay and AppointmentDay columns and used Excel and Python Pandas to convert date values into a consistent format."

Python example:
df["scheduled_day"] = pd.to_datetime(    df["scheduled_day"],    errors="coerce")
df["appointment_day"] = pd.to_datetime(    df["appointment_day"],    errors="coerce")

Q7. What are common data cleaning challenges?
Interview-ready answer:

"Common data cleaning challenges include missing values, duplicate records, inconsistent data formats, outliers, incorrect data types, spelling mistakes and invalid values.

These problems can affect data accuracy and produce incorrect analysis.

To handle them, I use Excel and Python Pandas to identify errors, clean the data, standardize formats and validate the results.

In my Medical Appointment No-Show project, I checked missing values, duplicate records, column names, date formats and invalid age values."

Common challenges to remember:
1. Missing values
2. Duplicate records
3. Inconsistent formats
4. Outliers
5. Incorrect data types
6. Spelling mistakes
7. Invalid values
Remember: Missing, Duplicate, Inconsistent, Incorrect and Invalid data.


Q8. How can you check data quality?
Interview-ready answer:

"Data quality means checking whether the dataset is accurate, complete, consistent, valid and reliable.

I check data quality by identifying missing values, checking duplicate records, validating data types, checking unusual values and verifying consistent formats.

In Python Pandas, I use functions like isnull().sum(), duplicated().sum(), info() and describe() to inspect the dataset.

In my Medical Appointment No-Show project, I used Excel and Python to check and validate the dataset before analysis."

Python example:
Check dataset structure
print(df.shape)
Check data types
print(df.info())
Check missing values
print(df.isnull().sum())
Check duplicates
print(df.duplicated().sum())
Statistical summary
print(df.describe())

------------------------ E    N     D -------------------------------------------


