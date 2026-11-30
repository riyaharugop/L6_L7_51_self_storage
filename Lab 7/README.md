# Lab 7 – Fuzz Testing

## About

This lab focuses on fuzz testing a Self Storage application using Hypothesis and pytest.

Fuzz testing automatically generates different inputs, including unexpected and invalid inputs, to identify errors and improve application robustness.

## Functions Tested

- `parse_rental()` – Parses storage unit and rental duration.
- `duration_average()` – Calculates the average rental duration.
- `payable_rent()` – Calculates payable rent after tax and discount.

## Files

| File | Description |
|---|---|
| `self_storage.py` | Fixed Self Storage application |
| `test_self_storage.py` | Hypothesis-based fuzz tests |
| `Original_Application_51.png` | Original application execution |
| `Fuzz_Test_Failures_51.png` | Initial fuzz testing failures |
| `Fuzz_Test_Passed_51.png` | Successful fuzz testing results |
| `Fixed_Application_51.png` | Fixed application execution |
| `Lab7_Fuzz_Testing_Report_51.pdf` | Final lab report |

## Testing Results

- Initial fuzz testing identified errors in all three functions.
- The application was modified to handle invalid inputs safely.
- All three fuzz tests passed after fixing the application.

## Tools Used

- Python
- Hypothesis
- pytest

Refer to the main repository README for overall project information.
