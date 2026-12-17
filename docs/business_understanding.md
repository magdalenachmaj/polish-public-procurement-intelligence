# Business Understanding

## 1. Project Overview

The **Polish Public Procurement Intelligence** project aims to analyze the Polish public procurement market using publicly available data published by the Public Procurement Office through the e-Zamówienia platform.

The project focuses on transforming raw procurement notices into structured, reliable, and analysis-ready data that can support business insights and data-driven decision-making.

## 2. Business Problem

Public procurement generates a large volume of information about purchasing activities conducted by public institutions.

However, raw procurement notices are not always easy to analyze. Information is distributed across individual announcements and may require extraction, cleaning, standardization, and aggregation before meaningful analysis can be performed.

This project addresses the challenge of turning publicly available procurement data into an organized analytical dataset.

## 3. Project Objectives

The main objectives are to:

- Collect public procurement notices from the official e-Zamówienia API.
- Extract relevant information from procurement announcements.
- Clean and standardize the collected data.
- Store structured data in a PostgreSQL database.
- Develop SQL transformations and data quality checks.
- Build an analytical data model.
- Create an interactive Power BI dashboard.
- Identify patterns and trends in the Polish public procurement market.

## 4. Data Source

The primary data source is the official e-Zamówienia platform and its public API.

**Source:** https://ezamowienia.gov.pl/

**API documentation:** https://edu.ezamowienia.gov.pl/pl/integracja/

The initial analysis focuses on domestic public procurement notices published in the Polish Public Procurement Bulletin (Biuletyn Zamówień Publicznych – BZP).

## 5. Scope of Analysis

The project initially focuses on:

- Procurement notice publication dates.
- Contracting authorities.
- Procurement categories and descriptions.
- Procurement procedures.
- Estimated contract values, where available.
- Procurement notice types.
- Trends in procurement activity over time.

The initial dataset covers selected procurement notices published in 2025.

The scope may be expanded in future development stages.

## 6. Key Business Questions

The analysis will aim to answer questions such as:

1. How does public procurement activity change over time?
2. Which contracting authorities publish the most procurement notices?
3. Which sectors and procurement categories are most active?
4. How are procurement activities distributed across Poland?
5. What are the trends in estimated procurement values?
6. Which procurement procedures are most frequently used?
7. Are there seasonal patterns in public procurement activity?

## 7. Data Limitations and Assumptions

The analysis must take into account several important limitations:

- The BZP dataset covers domestic procurement notices and does not represent the entire European public procurement market.
- A procurement notice does not necessarily mean that a contract was awarded or signed.
- An estimated contract value should not be interpreted as the actual final contract value.
- Some information may be missing, inconsistent, or presented in different formats.
- Data quality and completeness must be assessed during the extraction and transformation process.

These limitations will be considered when interpreting analytical results.

## 8. Expected Business Value

The project aims to demonstrate how publicly available procurement data can be transformed into useful business intelligence.

Potential benefits include:

- Better understanding of public sector purchasing activity.
- Identification of procurement market trends.
- Improved transparency through structured data analysis.
- Support for market research and supplier opportunity assessment.
- Demonstration of an end-to-end data analytics workflow.

## 9. Technical Approach

The project uses the following technologies:

- **Python** – data extraction, processing, and automation.
- **PostgreSQL** – relational database and data storage.
- **SQL** – data transformation, analysis, and quality checks.
- **Power BI** – data visualization and business reporting.
- **DAX** – analytical measures and calculations.
- **Git and GitHub** – version control and project documentation.

## 10. Project Development Roadmap

The project will be developed in the following stages:

1. Business understanding and project scope definition.
2. Data source exploration and API testing.
3. Automated data extraction.
4. Data cleaning and standardization.
5. PostgreSQL database development.
6. SQL transformations and analytical data modeling.
7. Data quality validation.
8. Power BI dashboard development.
9. Documentation and final portfolio presentation.