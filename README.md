# Saudi Central Bank (SAMA) Licensed Entities Scraper

> **Archived Project Note:** This is a historical web scraping project archived for portfolio reference. The target Saudi Central Bank (SAMA) website URLs, FooTable markup, or licensing categories may have changed since this code was written.

## Overview

A Selenium + XPath scraper that collects licensed financial institutions published by the Saudi Central Bank (`sama.gov.sa`) across six regulatory categories and consolidates them into a single Excel workbook (`sama_company_data.xlsx`).

## Supported Entity Categories

1. **Banks** (`LicensedBanks.aspx`)
2. **Finance** (`FinanceLicencedEntities.aspx`)
3. **Insurance** (`Licensed_Companies.aspx`)
4. **Payments** (`Licensed_Payment_Service_Providers_companies.aspx`)
5. **Licensed Money Exchange Centers** (`Licensed-Money-Exchangers-Centers.aspx`)
6. **Credit Information** (`CreditBureaus.aspx`)

## Extracted Fields

`Entity name/Company Name`, `Website link`, `Categories`, `Activity Type`, `Unified Number`, `Commercial Register Number`, `Licensing Number`, `License Expiration`, `License Status`, `ID Number`, `Group`, and `Scraped Url`.

## Project Structure

```text
saudi-central-bank-licensed-entities-scraper/
├── sama_scraper.py      # Selenium browser loader & XPath table extractor
├── requirements.txt     # Python dependencies
├── .gitignore
└── README.md
```

## Tech Stack

- **Browser Automation:** `selenium`, `chromedriver-binary`
- **HTML Parsing:** `scrapy` (`Selector` / XPath)
- **Data Export:** `pandas`, `openpyxl`

## Setup & Usage

### Prerequisites

- Python 3.9+
- Google Chrome installed (with a compatible `chromedriver-binary` version)

### Installation

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Running the Scraper

```bash
python sama_scraper.py
```

The consolidated output is saved to `sama_company_data.xlsx` in the project directory.

## Disclaimer

This repository is provided for educational and portfolio demonstration purposes only. Always comply with target websites' Terms of Service and applicable regulatory guidelines.
