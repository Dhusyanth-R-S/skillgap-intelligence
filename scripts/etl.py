"""Phase 1: Data Profiling for SkillGap & Hiring Market Intelligence Dashboard.

Reads data/data_jobs.csv.gz directly without decompressing or modifying the raw file.
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "data_jobs.csv.gz"


def profile_data(data_path: Path = DATA_PATH) -> pd.DataFrame:
    """Load and profile the raw 2023 job postings snapshot."""
    print(f"Loading raw dataset from: {data_path}")
    df = pd.read_csv(data_path, compression="gzip", low_memory=False)

    print("\n=== 1. SHAPE ===")
    print(f"Rows: {df.shape[0]:,} | Columns: {df.shape[1]}")
    print(f"Exact shape tuple: {df.shape}")

    print("\n=== 2. COLUMN NAMES & DTYPES ===")
    for col, dtype in df.dtypes.items():
        print(f"  {col:<28} {dtype}")

    print("\n=== 3. NULL PERCENTAGE PER COLUMN ===")
    null_counts = df.isna().sum()
    null_pcts = (null_counts / len(df)) * 100
    for col in df.columns:
        print(f"  {col:<28} {null_pcts[col]:6.2f}% ({null_counts[col]:,} nulls)")

    print("\n=== 4. DUPLICATE COUNT ===")
    dup_count = int(df.duplicated().sum())
    print(f"Exact duplicate rows: {dup_count:,}")

    print("\n=== 5. JOB_POSTED_DATE RANGE ===")
    posted_dt = pd.to_datetime(df["job_posted_date"], errors="coerce")
    nat_count = int(posted_dt.isna().sum())
    print(f"Min job_posted_date: {posted_dt.min()}")
    print(f"Max job_posted_date: {posted_dt.max()}")
    print(f"Unparseable / NaT dates: {nat_count:,}")

    print("\n=== 6. TOP 10 JOB_TITLE_SHORT COUNTS ===")
    top_roles = df["job_title_short"].value_counts(dropna=False).head(10)
    for role, count in top_roles.items():
        print(f"  {str(role):<30} {count:,}")

    print("\n=== 7. TOP 10 JOB_COUNTRY COUNTS ===")
    top_countries = df["job_country"].value_counts(dropna=False).head(10)
    for country, count in top_countries.items():
        print(f"  {str(country):<30} {count:,}")

    print("\n=== 8. INDIA ROW COUNT ===")
    india_count = int((df["job_country"] == "India").sum())
    print(f"India rows (job_country == 'India'): {india_count:,}")

    # Automated sanity assertions
    assert df.shape[0] > 0, "Dataset must not be empty"
    assert "job_posted_date" in df.columns, "Missing job_posted_date column"
    assert "job_title_short" in df.columns, "Missing job_title_short column"
    assert "job_country" in df.columns, "Missing job_country column"
    assert "job_skills" in df.columns, "Missing job_skills column"
    assert nat_count == 0, f"Found {nat_count} unparseable job_posted_date values"

    print("\n=== VERIFICATION SUMMARY ===")
    print("All Phase 1 profiling sanity assertions PASSED.")
    return df


if __name__ == "__main__":
    profile_data()
