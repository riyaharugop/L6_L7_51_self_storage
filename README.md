# Software Engineering Labs 6 & 7 – Self Storage

**Student:** Riya Harugop  
**SRN:** PES2UG24AM136

**Repository:** [L6_L7_51_self_storage](https://github.com/riyaharugop/L6_L7_51_self_storage)

## Overview

This repository contains the implementations and deliverables for Software Engineering Lab 6 and Lab 7. Both labs use a Self Storage application to demonstrate software testing techniques, code quality, and error handling.

## Labs Included

### Lab 6 – Code Coverage and Branch Coverage

- Implemented test cases for the Self Storage application.
- Performed code coverage analysis.
- Performed branch coverage analysis.
- Achieved **100% code coverage and 100% branch coverage**.
- Included screenshots of test results and coverage reports.

[View Lab 6](./Lab%206/)

### Lab 7 – Fuzz Testing

- Used Hypothesis and pytest for fuzz testing.
- Tested `parse_rental()`, `duration_average()`, and `payable_rent()`.
- Identified errors using automatically generated test inputs.
- Fixed the application to handle invalid inputs safely.
- Successfully reran all three fuzz tests.
- Included screenshots and the final PDF report.

[View Lab 7](./Lab%207/)

## Technologies Used

- Python
- pytest
- Hypothesis
- Coverage.py
- Git and GitHub

## Repository Structure

```text
L6_L7_51_self_storage/
│
├── README.md
│
├── Lab 6/
│   ├── README.md
│   ├── self_storage.py
│   ├── test_self_storage.py
│   └── Coverage screenshots
│
└── Lab 7/
    ├── README.md
    ├── self_storage.py
    ├── test_self_storage.py
    ├── Original and fixed application screenshots
    ├── Fuzz testing screenshots
    └── Lab7_Fuzz_Testing_Report_51.pdf
```

## Running the Tests

Install the required packages:

```bash
python -m pip install pytest hypothesis coverage
```

Run Lab 6 tests:

```bash
python -m pytest "Lab 6/test_self_storage.py" -v
```

Run Lab 7 tests:

```bash
python -m pytest "Lab 7/test_self_storage.py" -v
```

## Author

**Riya Harugop**  
Software Engineering Lab – PES University
