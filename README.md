# Car-rental
Python programmed car rental management system that uses text files to manage vehicles, customers, rentals and transactions.

# Car Rental Management System

A Python programmed terminal application for managing car rentals, customers, vehicle availability and  transactions.

## Overview

This project was to practice Python programming, functions, loops, conditional statements, file handling and date/time operations.

The application uses text files to store information, to allow vehicle rentals and customer records to remain available between program executions.

## Features

- **List available cars:** Displays vehicles that are not currently rented, including their registration number, model, daily price and properties.
- **Rent a car:** Checks vehicle availability and records a new rental.
- **Customer registration:** Registers new customers and identifies returning customers using their date of birth.
- **Input validation:** Checks customer age, birthday format, names and email addresses.
- **Return a car:** Calculates the rental duration and total rental cost before closing the rental.
- **Transaction history:** Saves completed rentals, including rental dates, duration and total price.
- **Revenue calculation:** Calculates the total amount earned from completed rentals.
- **File availability check:** Checks that all required text files exist before starting the application.

## Technologies Used

- Python 3
- `datetime` module
- File handling
- Lists and string operations
- Functions 
- Loops and conditional statements
- Exception handling (`try` / `except`)

## Project Structure

car-rental-system/
│
├── project.py
├── vehicles.txt
├── customers.txt
├── rentedVehicles.txt
├── transactions.txt
└── README.md

## Data Storage

The application uses four text files:

| File | Purpose |
|---|---|
| `vehicles.txt` | Stores the vehicle inventory and daily rental prices. |
| `customers.txt` | Stores registered customer information. |
| `rentedVehicles.txt` | Stores currently active rentals. |
| `transactions.txt` | Stores completed rental transactions. |

### File Formats

**vehicles.txt**

Registration,Model,DailyPrice,Property1,Property2

**customers.txt**

Birthday,FirstName,LastName,Email

**rentedVehicles.txt**

Registration,Birthday,RentalStartDate

**transactions.txt**

Registration,Birthday,RentalStartDate,ReturnDate,RentalDays,TotalPrice

Dates use the `DD/MM/YYYY` format, while timestamps use `DD/MM/YYYY HH:MM`.

## Rental Calculation

The rental cost is calculated using the vehicle's daily rental price and the total number of billable rental days.

Every started 24 hour period is counted as a full day. A rental lasting less than 24 hours is therefore charged as one full day.

Total Price = Rental Days × Daily Price

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Make sure all four required text files are in the same directory as `project.py`.
4. Open a terminal in the project directory.
5. Run the application:

```bash
python project.py
