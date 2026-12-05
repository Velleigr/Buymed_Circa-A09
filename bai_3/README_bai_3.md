# Bài 3 --- Eligible Product Discount Calculator (Version 2)

## Overview

Version 2 adds the required integer field `eligible`, which must be between zero and subtotal inclusive. Discount eligibility and calculation use `eligible`; free shipping and the payment total continue to use the full subtotal. All other v1 rules and the output schema remain unchanged.

## Prerequisites

-   Python 3 installed and available from the terminal.
-   Windows PowerShell or the VS Code integrated terminal.
-   Run commands from the assignment directory, not its `test` or `data` subdirectory.

Check Python:

``` powershell
python --version
```

No third-party packages are required. Regression testing also requires the original Bài 2 implementation and datasets.

## Project structure

Keep both assignments as sibling directories:

``` text
Work/
├── bai_2/
│   ├── starter_v1.py
│   └── data/
│       ├── sample_v1.json
│       ├── custom_test_v1.json
│       └── custom_test_results_v1.json
└── bai_3/
    ├── starter_v2.py
    ├── data/
    │   ├── sample_v2.json
    │   ├── custom_test_v2.json
    │   └── custom_test_results_v2.json
    ├── test/
    │   └── test_v2.py
    ├── output/
    └── README.md
```

The v2 extended filenames follow the latest debugging convention (without `_v2`). If the actual files use `_v2`, update the commands and test references consistently. Do not replace the original v1 datasets with v2 data.

## Run the program

From `Work`:

``` powershell
cd bai_3
python starter_v2.py data/sample_v2.json
python starter_v2.py data/custom_test.json
```

Standard input and formatted output are also supported:

``` powershell
Get-Content data/sample_v2.json -Raw | python starter_v2.py
python starter_v2.py data/sample_v2.json | python -m json.tool
```

## Expected sample output

``` json
[
  {"id":"S1","automatic_discount":0,"voucher_discount":0,"shipping":30000,"total":30000},
  {"id":"S2","automatic_discount":0,"voucher_discount":0,"shipping":30000,"total":30001},
  {"id":"S3","automatic_discount":0,"voucher_discount":0,"shipping":30000,"total":609999}
]
```

## Verify regression dependencies

``` powershell
Test-Path ..\bai_2\starter_v1.py
Test-Path ..\bai_2\data\sample_v1.json
Test-Path ..\bai_2\data\custom_test.json
Test-Path ..\bai_2\data\custom_test_results.json
Test-Path .\data\custom_test.json
Test-Path .\data\custom_test_results.json
```

All checks should return `True`. In `test_v2.py`, `V1_DATA_DIR` must refer to `bai_2/data` and `DATA_DIR` to `bai_3/data`.

## Run automated tests

``` powershell
python -m unittest discover -s ./test -p "test_v2.py" -v
```

The proposed suite contains 51 test methods, including 25 extended v2 orders (14 valid, 11 invalid) and regression comparisons against 31 original v1 orders (3 sample and 28 extended). Regression tests copy each original order, set `eligible = subtotal` where subtotal exists, and compare the complete v1 and v2 outputs.

To run only the regression tests (with `test/__init__.py` present):

``` powershell
python -m unittest test.test_v2.TestRegression -v
```

## Save execution and test results

``` powershell
New-Item -ItemType Directory -Force output | Out-Null
python starter_v2.py data/custom_test.json | Set-Content -Encoding utf8 output/result_v2.json
python -m unittest discover -s ./test -p "test_v2.py" -v 2>&1 | Tee-Object -FilePath output/test_results_v2.txt
```

A successful run should end with `Ran 51 tests` and `OK` if the suite is unchanged. This is the expected outcome, not a confirmed result. The latest supplied run had 46 passing methods, one failure and four errors related to dataset paths or filenames; rerun after correcting these references.

## Troubleshooting

-   `ModuleNotFoundError`: confirm both assignment folders are siblings and the test adds both folders to `sys.path` before importing the implementations.
-   `FileNotFoundError`: verify actual dataset filenames and directory paths.
-   `25 != 28`: the regression test is reading the v2 dataset instead of the original v1 dataset. Correct the path rather than changing the expected count.
-   Subprocess failure: run the corresponding `starter_v2.py` command directly to inspect the underlying error.
