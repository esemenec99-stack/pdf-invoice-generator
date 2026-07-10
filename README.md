# 📄 PDF Invoice Generator

A Python application that automatically generates professional PDF invoices from Excel data.

## Features

- Reads customer orders from Excel
- Generates one PDF invoice per customer
- Creates the output folder automatically
- Professional invoice layout
- Easy to customize

## Technologies

- Python 3
- openpyxl
- ReportLab

## Installation

Clone the repository:

```bash
git clone https://github.com/esemenec99-stack/pdf-invoice-generator.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python invoice_generator.py
```

## Input

The application reads data from:

```
orders.xlsx
```

Example:

| Customer | Product | Price |
|----------|---------|------:|
| John | Laptop | 1200 |
| Anna | Mouse | 40 |

## Output

The application creates PDF invoices in the `invoices/` folder.

Example:

```
invoices/
├── John.pdf
├── Anna.pdf
├── Mike.pdf
```

## Project Structure

```
pdf-invoice-generator/
│
├── invoice_generator.py
├── orders.xlsx
├── invoices/
├── requirements.txt
├── README.md
└── .gitignore
```

## Author

Yevheniia Semenets
