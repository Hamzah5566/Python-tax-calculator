# South African Income Tax Calculator

A small desktop application that works out annual income tax from a salary figure, using the
South African Revenue Service bracket table.

## What it demonstrates

- **A Tkinter interface** built with the grid geometry manager, wiring a button to a callback.
- **Progressive tax brackets.** Tax is not a flat percentage of income: each band is charged at
  its own rate, and the calculation adds a fixed amount for the bands already passed to the
  marginal rate on the remainder.
- **Handling monthly and annual input**, normalising to an annual figure before calculating.

## The brackets

Based on the SARS table for the 2023/2024 tax year:

| Taxable income (annual) | Tax |
|---|---|
| Up to R237 100 | 18% of income |
| R237 101 – R370 500 | R42 678 + 26% above R237 100 |
| R370 501 – R512 800 | R77 362 + 31% above R370 500 |
| R512 801 – R673 000 | R121 475 + 36% above R512 800 |
| R673 001 – R857 900 | R179 147 + 39% above R673 000 |
| R857 901 – R1 817 000 | R251 258 + 41% above R857 900 |
| Above R1 817 000 | R644 489 + 45% above R1 817 000 |

Rebates and medical credits are not applied, so the result is tax before those deductions.

## Running it

```bash
python income_tax_calculator.py
```

Enter a salary figure, type `Monthly` or `Yearly` in the second field, and choose **Calculate
Income Tax**.

## Built with

Python 3 and Tkinter, both standard library.
