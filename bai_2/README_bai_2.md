# Bài 2 --- Order Discount Calculator (Version 1)

## Overview

Calculate a 12% automatic discount when subtotal exceeds 580,000 VND, rounded down and capped at 110,000 VND. Waive shipping when subtotal is at least 1,170,000 VND. Validate required monetary fields as integers from 0 to 1,000,000,000, excluding booleans. Invalid orders return their ID and `INVALID_INPUT`.

## Prerequisites

-   Python 3 installed and available from the terminal.
-   Windows PowerShell or the VS Code integrated terminal.
-   Run commands from the assignment directory, not its `test` or `data` subdirectory.

Check Python:

``` powershell
python --version
```

No third-party packages are required; the implementation uses Python's standard library.

## Project structure

``` text
bai_2/
├── data/
│   ├── sample_v1.json
│   ├── custom_test_v1.json
│   └── custom_test_results_v1.json
├── test/
│   └── test_v1.py
├── output/
├── starter_v1.py
└── README.md
```

## Run the program

From `Work`:

``` powershell
cd bai_2
python starter_v1.py data/sample_v1.json
```

Run the extended dataset:

``` powershell
python starter_v1.py data/custom_test.json
```

Alternatively, use standard input:

``` powershell
Get-Content data/sample_v1.json -Raw | python starter_v1.py
```

Format the JSON output:

``` powershell
python starter_v1.py data/sample_v1.json | python -m json.tool
```

## Expected sample output

``` json
[
  {"id":"S1","automatic_discount":0,"voucher_discount":0,"shipping":30000,"total":30000},
  {"id":"S2","automatic_discount":0,"voucher_discount":0,"shipping":30000,"total":30001},
  {"id":"S3","automatic_discount":0,"voucher_discount":0,"shipping":30000,"total":609999}
]
```

## Run automated tests

``` powershell
python -m unittest discover -s ./test -p "test_v1.py" -v
```

The original suite contains 27 test methods, including validation, discount boundaries, shipping, complete order processing, 28 extended dataset cases, file input, standard input and empty arrays. The extended dataset contains 15 valid and 13 invalid orders. Expected results are stored in `data/custom_test_results.json`.

## Save execution and test results

``` powershell
New-Item -ItemType Directory -Force output | Out-Null
python starter_v1.py data/custom_test.json | Set-Content -Encoding utf8 output/result_v1.json
python -m unittest discover -s ./test -p "test_v1.py" -v 2>&1 | Tee-Object -FilePath output/test_results_v1.txt
```

A successful test run ends with `OK`. The actual number of methods may differ if the suite has been updated. The test log records the actual execution outcome.
