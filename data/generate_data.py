import pandas as pd
import numpy as np

def generate_data():
    rng = np.random.default_rng(55)
    n = 1200

    county = rng.choice(
        ["Nairobi", "Kisumu", "Nakuru",
         "Mombasa", "Nyeri", "Turkana"], n
    )

    school_type = rng.choice(
        ["Public", "Private"], n, p=[0.75, 0.25]
    )

    gender = rng.choice(["F", "M"], n)

    attendance_rate = rng.beta(8, 2, n).round(2)
    study_hours = rng.gamma(2.5, 2.0, n).round(1)

    base = (
        35 + 30 * attendance_rate
        + 2.2 * study_hours
        + np.where(school_type == "Private", 6, 0)
    )

    df = pd.DataFrame({
        "student_id": range(1, n + 1),
        "county": county,
        "school_type": school_type,
        "gender": gender,
        "attendance_rate": attendance_rate,
        "study_hours": study_hours,
        "math": np.clip(base + rng.normal(0, 8, n), 0, 100).round(),
        "english": np.clip(base + rng.normal(3, 7, n), 0, 100).round(),
        "science": np.clip(base + rng.normal(-2, 9, n), 0, 100).round()
    })

    return df

if __name__ == "__main__":
    df = generate_data()
    df.to_csv("student_performance.csv", index=False)
    print(df.head())
    print(df.shape)
