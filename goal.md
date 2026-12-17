# SkillGap & Hiring Market Intelligence Dashboard

## Execution Rule (Strict Stop-Gates)
Work strictly **ONE phase at a time**. After completing a phase:
1. Run automated sanity assertions and print the exact verification summary in the terminal.
2. **STOP** and wait for my reply: `"Approved — proceed to Phase X"`.
3. Do NOT create files or start code for the next phase until approved.

## Input Data Contract
- File: `data/data_jobs.csv.gz` (source: `lukebarousse/data_jobs`, 2023 global job postings snapshot).
- Pandas reads `.csv.gz` directly; do NOT decompress or overwrite the raw file.
- Label all outputs/UI transparently as a **2023 Job Market Snapshot**.

## Tech Stack
- **Data Layer:** Python (`pandas`, `sqlite3`, `scikit-learn` if needed for skill-vector scoring)
- **Database:** Normalized 3NF SQLite (`data/jobs.db`)
- **Frontend (Phase 4 — separate chat):** React + Vite + Tailwind + Recharts/Chart.js consuming `public/data/*.json`

## Phases
- **Phase 1 — Profile & Clean (`scripts/etl.py`):** Inspect shape, columns, dtypes, nulls, duplicates, date range, top roles (`job_title_short`), and countries. Wait for my sign-off on filtering/cleaning rules before finalizing.
  - Business rules baseline: keep all rows; never drop rows just for missing salary (flag as `Not Disclosed` and compute salary metrics only on disclosed rows); safely parse `job_skills` into clean lowercase lists.
- **Phase 2 — 3NF SQLite Database (`sql/schema.sql`, `sql/queries.sql`):** Build normalized tables (`jobs`, `companies`, `skills`, `job_skills`). Write analytical SQL queries (top skills by role, monthly trends, remote vs. onsite, degree requirements, salary medians with sample sizes).
  - Assertions required: row count matches cleaned DataFrame; no duplicate primary keys; no row multiplication in joins.
- **Phase 3 — Export Dashboard Data (`public/data/*.json`):** Export compact, pre-aggregated JSON files from SQLite for the frontend (overview KPIs, role/country filters, skill demand & co-occurrence, monthly trends, salary bands, and skill-weight vectors for the Resume-to-Role Matcher).
  - Assertions required: JSON files load cleanly, match SQL totals, and contain no `NaN`/`Infinity`.
- **Phase 4 — Interactive Dashboard (Fresh Chat):** Build KPI overview, Skill Demand & Co-Occurrence explorer, Salary & Experience explorer, and Resume-to-Role Matcher (paste resume -> match score, matched skills, missing high-frequency skills).
- **Phase 5 — Polish & Deploy:** Verify `.gitignore`, update `README.md`, commit cleanly, and prepare for Vercel deployment.