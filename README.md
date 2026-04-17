# Code Refactoring Project (Python)

## Project Overview
This project demonstrates the application of code refactoring principles to improve the quality of a legacy Python script. The goal was to transform a "spaghetti-code" order processing function into a clean, maintainable, and object-oriented system while preserving its original functionality.

## Project Structure
- `original_code.py`: The initial version of the code containing multiple "code smells."
- `refactored_code.py`: The improved version of the code after applying 10+ refactoring techniques.
- `тести/test_cases.py`: A suite of 20 unit tests to ensure functional parity between both versions.
- `документи/refactoring_report.md`: Detailed documentation of the changes and metrics.

## How to Run

### Running the Code
To see the refactored code in action:
```bash
python refactored_code.py

Running the Tests
To verify the functionality and ensure no regressions occurred:

Ensure you are in the project root directory.

Run the following command:

Bash
python -m unittest тести/test_cases.py
