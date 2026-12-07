# 🚗 Smart Parking Management System

## 📌 Project Overview

The **Smart Parking Management System** is a Python-based application designed to simplify parking slot management in shopping malls and other parking facilities.

The system manages vehicle entry and exit, validates Indian vehicle registration number formats, allocates available parking slots, and displays real-time parking availability.

## ✨ Features

- **Parking Slot Management:** Maintains a total capacity of 50 parking slots.
- **Vehicle Entry:** Accepts vehicle registration numbers.
- **Number Plate Validation:** Validates Indian vehicle registration number formats using Python Regular Expressions (Regex).
- **Automatic Slot Allocation:** Assigns an available parking slot to each vehicle.
- **Duplicate Entry Prevention:** Prevents the same vehicle from being parked multiple times.
- **Vehicle Exit:** Removes the vehicle and releases its parking slot.
- **Parking Availability:** Displays total, occupied, and available slots.
- **Parking Full Notification:** Displays a message when all parking slots are occupied.

## 🛠️ Technologies Used

- Python 3
- Regular Expressions (`re` module)
- Lists
- Conditional Statements
- While Loops
- User Input and Output

## 📂 Project Structure

```text
smart-parking-system/
│
├── smart_parking.py
└── README.md
```

## ⚙️ Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/Udaymalipatil/smart-parking-system.git
```

### Step 2: Navigate to the Project Directory

```bash
cd smart-parking-system
```

### Step 3: Run the Python Program

```bash
python smart_parking.py
```

## 🚘 Indian Vehicle Number Validation

The system uses Regular Expressions to validate standard Indian vehicle registration number formats.

**Example:**

- Valid format: `KA01AB1234`
- Invalid format: `KA1AB1234`

The validation checks the registration number format and does not verify actual government registration records.

## 🖥️ Application Menu

```text
--- SMART PARKING SYSTEM ---

1. Vehicle Entry
2. Vehicle Exit
3. Display Available Slots
4. Exit

Enter your choice:
```

## 🔮 Future Enhancements

- MySQL database integration for permanent data storage.
- Flask-based web application.
- Real-time parking slot dashboard.
- Automatic number plate recognition using OpenCV and OCR.
- QR-code-based vehicle entry and exit.
- Parking fee calculation and online payment integration.
- Parking history and revenue reports.

## 🎯 Project Objective

The main objective is to reduce manual parking management, improve slot utilization, prevent duplicate vehicle entries, and provide an organized parking management solution.

## 👨‍💻 Author

**Uday Malipatil**

GitHub: https://github.com/Udaymalipatil
