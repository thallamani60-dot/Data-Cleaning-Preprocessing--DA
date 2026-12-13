# Excel formulas – Task 1

Assuming headers are in row 1 and data runs from row 2 to row 110528.

## Dataset size
- Records: `=COUNTA(A2:A110528)`
- Column headings: `=COUNTA(A1:N1)`

## Missing values
Use `=COUNTBLANK(A2:A110528)` and change the column letter for each field:
A PatientId, B AppointmentID, C Gender, D ScheduledDay, E AppointmentDay,
F Age, G Neighbourhood, H Scholarship, I Hipertension, J Diabetes,
K Alcoholism, L Handicap, M SMS_received, N No-show.

## Text cleanup
- Remove leading/trailing and repeated spaces: `=TRIM(C2)`
- Uppercase: `=UPPER(G2)`
- Lowercase: `=LOWER(G2)`
- Proper case: `=PROPER(G2)`

Use only the transformation appropriate to the field. Do not alter category meaning.

## Date conversion
- ScheduledDay: `=DATEVALUE(LEFT(D2,10))`
- AppointmentDay: `=DATEVALUE(LEFT(E2,10))`
Then format the converted cells as Custom `dd-mm-yyyy`.
These formulas assume the first 10 characters are a valid YYYY-MM-DD date.

## Data type / validity checks
- Check numeric value: `=ISNUMBER(F2)`
- Check Excel date serial: `=ISNUMBER(D2)`
- Count negative ages: `=COUNTIF(F2:F110528,"<0")`

## Duplicate rows
Use Data > Remove Duplicates on a backup copy, selecting all 14 columns.
For a helper formula to flag repeated full rows, use COUNTIFS across all 14 fields;
the first occurrence is not flagged. Prefer Excel's Remove Duplicates for this task.
