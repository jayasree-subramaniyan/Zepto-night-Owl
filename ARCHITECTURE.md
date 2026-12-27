# Architecture

## Data Flow

```mermaid
flowchart LR
    A["Raw CSV / JSON\n(data/)"] --> B["SQL Cleaning\n(sql/01_clean.sql)"]
    B --> C["Analysis Scripts\n(analysis/*.py)"]
    C --> D["Pre-computed Outputs\n(outputs/*.csv)"]
    B --> E["Compact Export\n(app_data/orders.csv.gz)"]
    D --> F["Metrics Layer\n(dashboard/metrics.py)"]
    E --> F
    F --> G["Streamlit App\n(app.py)"]
```

## Data Model (`sql/01_clean.sql`)

| Table | Grain | Purpose |
| --- | --- | --- |
| `std` | One row per raw order/refund record | Standardizes numeric types, maps 13 city variants to 4 canonical cities, and converts UTC (`legacy_pos`) timestamps to IST (`+330 minutes`). |
| `dedup` | One row per unique `order_id` | Removes duplicate rows (including copies that differed only in city spelling or timezone) deterministically via `ROW_NUMBER()` with `created_ist, rowid` tie-break. |
| `no_test` | One row per non-test `order_id` | Excludes internal/QA test orders (`is_test != 'False'`). |
| `orders_clean` | One row per non-refund order | Aggregates negative `REFUNDED` (`-R`) rows onto their parent order, attaches `hour`, `band`, `since_launch`, and `experiment_group`. |
| `store_cost` | One row per city | Computes fixed night store cost per city (`night_enabled` stores × distinct post-launch nights × ₹2,300), including empty store-nights. |
| `econ` | One row per delivered order | Joins hourly rider cost, packaging (`₹7.00`), and allocated night store cost onto delivered orders only for unit economics and Q1–Q12. |

## Key Trade-offs

- **Pre-computed outputs vs. live computation:** Summary tables (`outputs/*.csv`) and the cleaned orders export (`app_data/orders.csv.gz`) are pre-computed by the offline pipeline so the deployed dashboard does not need raw `data/` files or heavy SQLite/scipy work on every cold start, at the cost of requiring a pipeline re-run whenever raw data changes.
- **Categorical dtypes for memory:** `load_orders()` converts low-cardinality string columns (`city`, `store_id`, `band`, `experiment_group`, `hour_band`, `week_label`, and ordered `date`) to `category` and `week` to `int16` while keeping money and minute columns as `float64`—reducing DataFrame memory and app RSS with zero numeric drift.
- **Streamlit Community Cloud limits:** Cold starts take roughly 15–45 seconds after idle sleep, and container memory is constrained. `@st.cache_data` on `get_data()`, compact gzipped input, and categorical dtypes keep runtime usage within free-tier limits.
- **Holm correction choice:** Holm-Bonferroni step-down adjustment (`analysis/multiplicity.py`) controls family-wise error across the 8 primary post-launch metrics without being as conservative as plain Bonferroni, while keeping the significance decision transparent (`all_cm0` is not significant at 5% after correction; `night_cm0` and `night_orders` remain strongly significant).
- **Night store cost allocation:** `sql/01_clean.sql` allocates each city's fixed night store cost evenly across that city's delivered night orders for order-level margin reporting, while `store_performance()` in `dashboard/metrics.py` charges each store `nights × ₹2,300` directly. Both sum to the exact same total fixed cost per city and overall.
