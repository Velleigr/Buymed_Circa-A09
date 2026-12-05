# Bài 1 — Order Data Audit and Revenue Analysis

## Overview

Validate order records, exclude ineligible transactions, convert USD to
VND at 24,900 VND per USD, and aggregate revenue by customer using the
`orders_audit.ipynb` Jupyter notebook.

## Prerequisites

- Python 3
- Jupyter Notebook or VS Code with the Python and Jupyter extensions
- Pandas

From the common `Work` directory, open PowerShell and run:

``` powershell
cd bai_1
python -m pip install pandas notebook ipykernel
```

If using an existing Anaconda environment with these packages installed,
installation is unnecessary.

## Project structure

``` text
bai_1/
├── data/
│   ├── orders.csv
│   └── report.txt
├── output/
│   ├── clean.csv
│   ├── excluded.csv
│   ├── summary.json
│   └── report_corrected.txt
├── orders_audit.ipynb
└── README.md
```

The input and output locations are assumed; verify that they match the
paths defined in the notebook.

## Run the notebook

### Option 1: Jupyter Notebook

From inside `bai_1`, run:

``` powershell
python -m notebook orders_audit.ipynb
```

1.  Open `orders_audit.ipynb` in the browser if it does not open
    automatically.
2.  Select a Python kernel with Pandas installed.
3.  Restart the kernel and run all cells from top to bottom using the
    Kernel or Run menu.
4.  Confirm that every cell completes without errors.
5.  Save the notebook and inspect the generated output files.

### Option 2: Visual Studio Code

1.  Open the `bai_1` folder in VS Code.
2.  Open `orders_audit.ipynb`.
3.  Click **Select Kernel** and choose the Python environment containing
    Pandas.
4.  Restart the kernel, then click **Run All**.
5.  Save the notebook and verify the output files.

If relative paths fail, check the notebook working directory with
`Path.cwd()` after importing `Path` from `pathlib`. It should match the
directory expected by the notebook’s input and output paths.

## Expected outputs

| File                          | Contents                                                 |
|-------------------------------|----------------------------------------------------------|
| `output/clean.csv`            | Valid orders: `order_id`, `customer_id`, `revenue_vnd`   |
| `output/excluded.csv`         | Excluded records: `row`, `order_id`, `reason`            |
| `output/summary.json`         | Valid order count, total revenue and revenue by customer |
| `output/report_corrected.txt` | Written analysis, prepared separately                    |

Inspect the generated files in PowerShell:

``` powershell
Get-Content output/clean.csv
Get-Content output/excluded.csv
Get-Content output/summary.json
```

## Verify the results

| Metric                           | Expected result |
|----------------------------------|----------------:|
| Input records (excluding header) |              50 |
| Valid orders                     |              20 |
| Excluded records                 |              30 |
| Total revenue (VND)              |       9,822,100 |
| Highest-revenue customer         |             C02 |
| C02 revenue (VND)                |       2,740,000 |

Check that valid and excluded records total 50 and that customer revenue
values sum to 9,822,100 VND. The exclusion reason priority is DUPLICATE,
STATUS, MISSING_AMOUNT, NEGATIVE_AMOUNT, CURRENCY. CSV row numbers
include the header as row 1.

The expected figures are based on the supplied results, not an
independent execution against the source CSV. Revenue alone does not
establish profitability or justify allocating all promotional spending
to C02.
