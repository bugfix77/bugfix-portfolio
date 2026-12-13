# Bugfix Portfolio — 77 Studio

Runnable portfolio samples by 77 Studio. Every sample ships with tests and a plain-language explanation, so you can verify the work yourself: **Fixed · Tested · Explained.**

> **Status:** All four samples are live in this repository. Clone it and run any sample directly — see "How to run" below.

See also our Free Tools Library (30 tools): https://github.com/bugfix77/free-tools

## Samples

### 1. `demo_cart.py` — E-commerce cart bug fix
A shopping-cart module with three classic bugs reproduced, fixed, and proven with tests:
- a shared-state leak between carts,
- float-money drift on totals,
- a phantom empty page in pagination.

Run it:
```bash
python demo_cart.py
```

### 2. `demo_data_clean.py` — Data cleaning
Turns a messy sales CSV (mixed date formats, duplicate rows, stray currency symbols, inconsistent product names) into trustworthy daily revenue figures, with every change logged so the cleanup can be audited.

Run it:
```bash
python demo_data_clean.py
```

### 3. `demo_weekly_sales.py` — Weekly e-commerce sales report
Builds a weekly sales summary for e-commerce sellers from raw order data: revenue by day, top products, refunds, and week-over-week change, printed as a clean report.

Run it:
```bash
python demo_weekly_sales.py
```

### 4. `demo_maintenance_report.py` — Monthly maintenance report
Generates a monthly project health-check report: dependency and file checks, recent changes, and a short list of small fixes worth doing next.

Run it:
```bash
python demo_maintenance_report.py
```

## How to run

Requirements: Python 3.10 or newer. Samples use only the standard library unless the sample itself notes otherwise.

```bash
git clone https://github.com/bugfix77/bugfix-portfolio.git
cd bugfix-portfolio

# Run any sample directly
python demo_cart.py
python demo_data_clean.py
python demo_weekly_sales.py
python demo_maintenance_report.py
```

Each sample is self-contained: it prints what it does, runs its checks, and exits with code `0` when everything passes.

## What a delivery looks like

Fixed price agreed up front. Delivery includes the code, the test that caught the bug, and a root-cause note in plain language. No homework, no cheating tools, no unauthorized scraping.

## Contact

Find 77 Studio on Fiverr: Coming soon

Until the Fiverr link is live, please contact us via the platform where you found us.
