import pandas as pd

INPUT_FILE = "dataset/Data_Cleaning_Project.xlsx"

# 1. Load the raw dataset
df = pd.read_excel(INPUT_FILE)
print("Original shape:", df.shape)

# Keep the 14 original dataset columns (exclude any Excel helper columns)
df = df.iloc[:, :14].copy()

# 2. Inspect data quality
print("\nData types:")
print(df.dtypes)
print("\nMissing values:")
print(df.isna().sum())
print("\nExact duplicate rows:", df.duplicated().sum())

# 3. Clean column names
df.columns = (
    df.columns.astype(str)
    .str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace("-", "_", regex=False)
)

# Correct known source spelling/label variations
df = df.rename(columns={
    "hipertension": "hypertension",
    "handcap": "handicap"
})

# 4. Remove exact duplicate rows
duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates()

# 5. Standardize text columns
for col in ["gender", "neighbourhood", "no_show"]:
    if col in df.columns:
        df[col] = df[col].astype("string").str.strip()

if "gender" in df.columns:
    df["gender"] = df["gender"].str.upper()
if "neighbourhood" in df.columns:
    df["neighbourhood"] = df["neighbourhood"].str.upper()
if "no_show" in df.columns:
    df["no_show"] = df["no_show"].str.capitalize()

# 6. Convert date columns to datetime
for col in ["scheduled_day", "appointment_day"]:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors="coerce", utc=True)
        df[col] = df[col].dt.tz_convert(None)

# 7. Preserve IDs as identifiers, not measurements
for col in ["patient_id", "appointment_id"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64").astype("string")

# 8. Convert numeric fields
numeric_cols = [
    "age", "scholarship", "hypertension", "diabetes",
    "alcoholism", "handicap", "sms_received"
]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")

# 9. Flag invalid negative ages; do not invent replacement values
invalid_age_count = 0
if "age" in df.columns:
    invalid_age_count = int((df["age"] < 0).sum())
    df.loc[df["age"] < 0, "age"] = pd.NA

# 10. Final quality checks
missing_after = df.isna().sum()
print("\nMissing values after cleaning:")
print(missing_after)
print("\nFinal shape:", df.shape)
print("Negative age values changed to missing:", invalid_age_count)

# 11. Export outputs
df.to_csv(
    "dataset/cleaned_dataset.csv",
    index=False,
    date_format="%d-%m-%Y %H:%M:%S"
)
with pd.ExcelWriter(
    "dataset/cleaned_dataset.xlsx",
    engine="openpyxl",
    datetime_format="DD-MM-YYYY HH:MM:SS"
) as writer:
    df.to_excel(writer, index=False, sheet_name="cleaned_data")

summary = pd.DataFrame({
    "cleaning_activity": [
        "duplicate_rows_removed",
        "negative_age_values_flagged",
        "remaining_missing_values",
        "final_rows",
        "final_columns"
    ],
    "result": [
        duplicates_removed,
        invalid_age_count,
        int(missing_after.sum()),
        len(df),
        len(df.columns)
    ]
})
summary.to_csv("documentation/cleaning_summary.csv", index=False)
print("\nCleaning completed.")
