# Bank Management System (Python)
 Overview

The Bank Management System is a Python-based application developed using **Object-Oriented Programming (OOP)** principles.  
It simulates essential banking operations such as:

- Balance Enquiry  
- Cash Deposit  
- Cash Withdrawal  
- Secure PIN Authentication  

This project demonstrates the implementation of core transaction logic and security validation in a simplified banking environment.

---

## Key Features

- Account Security 
  Transactions are protected through PIN-based authentication.

- Limited Login Attempts 
  Users are allowed only **three attempts** to enter the correct PIN before access is blocked.

- Deposit Module with Validation
  Deposits are accepted only if they follow standard banking constraints.

- Withdrawal Module with Validation  
  Withdrawals follow similar validation rules and update the account balance accordingly.

- Centralized Bank Information 
  Common bank details such as IFSC code and branch location are maintained as class-level attributes.

---

## Functional Modules

1. Balance Enquiry
The system verifies the customer PIN before displaying the available balance.

2. Deposit Transaction
Allows the user to deposit funds after authentication.
Validation Rules:
    Amount must be a multiple of ₹100
    Minimum deposit: ₹100
    Maximum deposit: ₹50,000

3. Withdrawal Transaction
Allows the user to withdraw funds securely.
Validation Rules:
    Amount must be a multiple of ₹100
    Minimum withdrawal: ₹100
    Maximum withdrawal: ₹50,000

## Authentication Mechanism
All transactions require PIN verification:
Maximum attempts: 3
On failure, the account is temporarily locked.
