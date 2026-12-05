# Conditions and Loops Assessment

**Repository:** `python-conditions-loops-assessment`  
**Author:** Maria Shabbir  
**GitHub Username:** `Maria7-devloper`  
**Email:** mariashabbirdev@gmail.com

## Project Overview

This project contains two separate Python command-line programs created for the Conditions and Loops assessment. The first program evaluates a student's scholarship eligibility. The second processes pharmacy medicine sales, updates remaining stock, and calculates daily revenue.

## 1. Student Scholarship Eligibility System

File: `student_scholarship_system.py`

The program asks for the student's name, marks percentage, attendance percentage, and monthly family income. It validates the entries and checks these eligibility rules:

- Marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.
- Eligible students with marks of 90% or above receive a Full Scholarship.
- Eligible students with marks from 80% to below 90% receive a Partial Scholarship.
- If the student is not eligible, every failed condition is listed in the evaluation report.

## 2. Smart Pharmacy Inventory and Sales System

File: `pharmacy_inventory_system.py`

The program asks how many medicines will be processed and uses a `for` loop with `range()` to process each one. For every medicine, it asks for the name, available stock, unit price, and quantity sold. It prevents selling more units than are available, calculates the sale amount and remaining stock, and warns when remaining stock is below 10 units. An accumulator tracks total revenue, while a counter tracks medicines that need restocking.

## Python Concepts Used

- `input()` and `print()`
- Variables and meaningful variable names
- Data types and type conversion (`int`, `float`)
- Conditional statements: `if`, `elif`, `else`
- `for` loops and `range()`
- `while` loops for input validation
- Conditions inside loops
- Lists for collecting scholarship ineligibility reasons
- Counters and accumulators
- Arithmetic operators
- Functions and `if __name__ == "__main__":`

## How to Run

Python 3 must be installed.

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run either program:

```bash
python student_scholarship_system.py
```

```bash
python pharmacy_inventory_system.py
```

On some systems, use `python3` instead of `python`.

## Sample Input and Output

### Scholarship program

**Sample input**

```text
Student name: Ayesha
Marks percentage: 92
Attendance percentage: 90
Monthly family income: 45000
```

**Sample output (summary)**

```text
Student Name          : Ayesha
Marks                 : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 45,000.00
Eligibility Status    : ELIGIBLE
Scholarship Award     : Full Scholarship
```

### Pharmacy program

**Sample input**

```text
Number of medicines: 2

Medicine 1:
Name: Paracetamol
Available stock: 30
Price per unit: 20
Quantity sold: 8

Medicine 2:
Name: Vitamin C
Available stock: 12
Price per unit: 15
Quantity sold: 5
```

**Sample output (summary)**

```text
Paracetamol sale amount: Rs. 160.00
Paracetamol remaining stock: 22
Vitamin C sale amount: Rs. 75.00
Vitamin C remaining stock: 7
LOW-STOCK WARNING: This medicine needs restocking.

Medicines processed   : 2
Total revenue         : Rs. 235.00
Medicines to restock  : 1
```

## Unit Cases, Test Cases, and Test Results

The following are manual test scenarios for checking the program behavior. “Expected result” describes the result to verify when running the program.

### Scholarship test cases

| Test | Input scenario | Expected result |
|---|---|---|
| S1 | Marks 95, attendance 90, income Rs. 40,000 | Eligible; Full Scholarship |
| S2 | Marks 85, attendance 88, income Rs. 50,000 | Eligible; Partial Scholarship |
| S3 | Marks 79, attendance 90, income Rs. 40,000 | Not eligible; marks reason shown |
| S4 | Marks 90, attendance 84, income Rs. 60,000 | Not eligible; attendance and income reasons shown |
| S5 | Empty name, then valid name | Empty name rejected; program asks again |
| S6 | Marks 101 or attendance -1 | Invalid percentage rejected; program asks again |
| S7 | Income -1 | Invalid income rejected; program asks again |

### Pharmacy test cases

| Test | Input scenario | Expected result |
|---|---|---|
| P1 | Stock 30, sold 8, price Rs. 20 | Sale Rs. 160; remaining stock 22 |
| P2 | Stock 12, sold 5, price Rs. 15 | Sale Rs. 75; remaining stock 7; low-stock warning |
| P3 | Stock 5, sold 8, then sold 3 | First quantity rejected; valid sale accepted |
| P4 | Stock 10, sold 10 | Remaining stock 0; low-stock warning |
| P5 | Negative stock, price, or quantity | Invalid value rejected |
| P6 | Empty medicine name | Empty name rejected; program asks again |

**Test result:** The programs are written with input-validation paths for the scenarios above. Run each case in Python to confirm the displayed output in your environment before submission.

## Project Structure

```text
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

## Author Details

- **Name:** Maria Shabbir
- **GitHub Username:** Maria7-devloper
- **Email:** mariashabbirdev@gmail.com
