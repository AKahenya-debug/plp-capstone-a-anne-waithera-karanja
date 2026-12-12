import pandas as pd

def clean_student_data(df):
    clean_df = df.copy()
    log = []

    initial_rows = len(clean_df)

    duplicates = clean_df.duplicated().sum()
    clean_df = clean_df.drop_duplicates()

    log.append({
        "issue": "Duplicate rows",
        "rows_affected": int(duplicates)
    })

    missing = clean_df.isnull().sum().sum()

    for column in clean_df.select_dtypes(include="number").columns:
        clean_df[column] = clean_df[column].fillna(
            clean_df[column].median()
        )

    for column in clean_df.select_dtypes(include="object").columns:
        clean_df[column] = clean_df[column].fillna("Unknown")

    log.append({
        "issue": "Missing values",
        "rows_affected": int(missing)
    })

    log.append({
        "issue": "Rows remaining",
        "rows_affected": len(clean_df)
    })

    return clean_df, pd.DataFrame(log)
