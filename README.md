# Polish Public Procurement Intelligence

## Project Overview

An end-to-end data analytics project focused on the Polish public procurement market.

The project uses public procurement notices published in the Polish Public Procurement Bulletin (Biuletyn Zamówień Publicznych – BZP) through the official e-Zamówienia platform.

The goal is to collect, process, analyze, and visualize public procurement data to identify market trends and patterns.

## Business Objectives

The analysis aims to explore:

- Public procurement market trends over time
- Most active contracting authorities
- Regional distribution of public procurement
- Procurement categories and industries
- Seasonal patterns in public procurement activity
- Market concentration among contracting authorities

## Data Source

Official BZP API provided by the e-Zamówienia platform:

https://edu.ezamowienia.gov.pl/pl/integracja/

## Technology Stack

- Python
- PostgreSQL
- SQL
- Power BI
- DAX
- Git and GitHub

## Project Structure

- `data/` – local data storage (excluded from Git)
- `docs/` – project documentation
- `notebooks/` – exploratory data analysis
- `src/` – Python source code
- `sql/` – SQL scripts
- `powerbi/` – Power BI reports
- `screenshots/` – project screenshots

## Current Progress

- [x] Business understanding and project scope
- [x] Python environment setup
- [x] PostgreSQL database setup
- [x] BZP API connection
- [x] HTML notice parsing
- [x] Initial data extraction
- [x] Data quality checks
- [ ] Data warehouse development
- [ ] Exploratory data analysis
- [ ] Power BI dashboard

## Important Data Limitations

A procurement notice does not necessarily mean that a contract was awarded.

Estimated procurement value should not be interpreted as the actual contract value.

The BZP dataset covers national public procurement notices and does not represent the full EU-wide procurement market.

---

Project developed for data analytics portfolio purposes.
