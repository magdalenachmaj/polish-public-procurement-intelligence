# Data Model Design

## 1. Overview

This document describes the implemented analytical data model for the Polish Public Procurement Intelligence project.

The model transforms public procurement notices published in the Polish Public Procurement Bulletin (BZP) into structured data suitable for analytical reporting and business intelligence.

The initial implementation focuses on domestic procurement notices of type `ContractNotice` published in January 2025.

PostgreSQL is used as the data warehouse, with the model designed to support future integration with Power BI.

The implemented model follows a dimensional modeling approach, with one central fact table, supporting dimensions, and a bridge table for the many-to-many relationship between procurement notices and CPV codes.

## 2. Source Dataset

The initial source dataset contains procurement notices published in January 2025.

| Metric | Value |
|---|---:|
| Total procurement notices | 7,564 |
| Unique objectId values | 7,564 |
| Unique tenderId values | 7,564 |
| Unique organizationId values | 3,919 |
| Unique organizationNationalId values | 3,818 |
| Unique CPV codes | 2,842 |
| Total CPV assignments | 25,465 |

The cleaned source dataset contains 20 columns describing procurement notices, contracting authorities, procurement classifications, and relevant dates.

The source data was loaded into the PostgreSQL staging table `stg_notices` before being transformed into the analytical model.

## 3. Implemented Data Model

The implemented model consists of:

- One central fact table.
- Four dimension tables.
- One bridge table.
- One staging table containing the cleaned source data.

### 3.1 Staging Table: stg_notices

The staging table stores the cleaned source dataset before transformation.

It contains 7,564 procurement notices and preserves the original source attributes required for loading the analytical tables.

### 3.2 Fact Table: fact_notices

The central fact table stores one record per procurement notice.

**Implemented columns:**

| Column | Description |
|---|---|
| notice_key | Surrogate primary key |
| object_id | Original BZP API notice identifier; unique |
| tender_id | Procurement procedure identifier |
| notice_type | Type of procurement notice |
| notice_number | Full notice number |
| bzp_number | BZP notice number |
| publication_date | Publication date and time |
| submitting_offers_date | Deadline for submitting offers |
| organization_key | Foreign key to dim_organizations |
| procurement_key | Foreign key to dim_procurement |
| order_object | Procurement subject description |
| procedure_result | Procurement procedure result, if available |
| client_type | Contracting authority classification code from the source |
| is_tender_amount_below_eu | Indicator of procurement value threshold |
| publication_date_key | Foreign key to dim_date for publication date |
| submitting_offers_date_key | Foreign key to dim_date for submission deadline |

The table contains 7,564 records.

The original `object_id` is retained as a unique business identifier, while `notice_key` is used as the surrogate primary key.

The table contains separate date keys for publication dates and submission deadlines, allowing the date dimension to serve two different analytical roles.

### 3.3 Dimension Table: dim_organizations

This dimension stores information about contracting authorities.

**Implemented columns:**

| Column | Description |
|---|---|
| organization_key | Surrogate primary key |
| organization_id | Original BZP organization identifier; unique |
| organization_national_id | National organization identifier |
| organization_name | Contracting authority name |
| organization_city | City |
| organization_province | Province |
| organization_country | Country |

The dimension contains 3,919 organization records.

The original `organizationId` is used to distinguish organizations in the source system.

The `organizationNationalId` is treated as an additional attribute rather than a unique identifier.

This decision is based on data profiling, which identified 47 national identifiers associated with multiple organization IDs.

These records may represent branches or organizational units of larger institutions.

The `client_type` attribute is stored in `fact_notices` rather than in this dimension because profiling identified 96 organizations with more than one `client_type` value across their notices.

### 3.4 Dimension Table: dim_procurement

This dimension stores procurement classification attributes.

**Implemented columns:**

| Column | Description |
|---|---|
| procurement_key | Surrogate primary key |
| order_type | Procurement category |
| tender_type | Procurement procedure type |

The dimension contains 13 unique combinations of `order_type` and `tender_type`.

The initial dataset contains three distinct order types:

- Delivery
- Services
- Works

It also contains six distinct tender type codes.

### 3.5 Dimension Table: dim_date

The date dimension supports time-based analysis.

**Implemented columns:**

| Column | Description |
|---|---|
| date_key | Integer date key in YYYYMMDD format |
| full_date | Calendar date |
| day_number | Day of month |
| month_number | Month number |
| month_name | Month name |
| quarter_number | Quarter number |
| year_number | Calendar year |

The dimension contains 475 calendar dates, covering the period from January 1, 2025, to April 20, 2026.

The model supports analysis based on publication dates and submission deadlines through two separate foreign key relationships to the same date dimension.

### 3.6 Dimension Table: dim_cpv

This dimension stores unique CPV classification codes.

**Implemented columns:**

| Column | Description |
|---|---|
| cpv_key | Surrogate primary key |
| cpv_code | Official CPV code |
| cpv_description | Official CPV description in Polish |

The dimension contains 2,842 unique CPV codes.

CPV codes were extracted from the source text using a regular expression matching the standard code format. This approach avoids incorrectly splitting descriptions containing commas.

Official CPV descriptions were populated using the Polish-language descriptions from the official CPV reference dictionary.

The source dictionary contains 9,454 CPV codes, of which 2,842 are used in the analyzed procurement notices. All 2,842 codes in `dim_cpv` were successfully matched with their Polish descriptions.

### 3.7 Bridge Table: bridge_notice_cpv

A procurement notice may contain multiple CPV codes, and the same CPV code may occur in multiple notices.

The bridge table represents this many-to-many relationship.

**Implemented columns:**

| Column | Description |
|---|---|
| notice_key | Foreign key to fact_notices |
| cpv_key | Foreign key to dim_cpv |

The table contains 25,465 notice-to-CPV assignments.

A composite primary key consisting of `notice_key` and `cpv_key` prevents duplicate notice-to-CPV relationships.

Foreign key constraints ensure that each relationship references an existing notice and an existing CPV code.

## 4. Data Quality Findings and Validation

Initial profiling and subsequent PostgreSQL validation identified the following:

- No duplicate `objectId` values.
- No duplicate `tenderId` values.
- Two missing `submittingOffersDate` values.
- All `procedureResult` values are missing in the initial dataset.
- No missing CPV values were identified.
- All records have `isTenderAmountBelowEU = True`.
- Each `organizationId` is associated with only one organization name in the analyzed dataset.
- 47 `organizationNationalId` values are associated with multiple organization IDs.
- 96 organizations have more than one `client_type` value across their notices.

The following PostgreSQL validation results were confirmed:

| Validation | Result |
|---|---:|
| Records in fact_notices | 7,564 |
| Unique object_id values | 7,564 |
| Unique notice_key values | 7,564 |
| Notices with organization relationship | 7,564 |
| Notices with procurement relationship | 7,564 |
| Notices with publication date relationship | 7,564 |
| Notices with submission date relationship | 7,562 |
| Records in dim_organizations | 3,919 |
| Records in dim_procurement | 13 |
| Records in dim_date | 475 |
| Records in dim_cpv | 2,842 |
| Records in bridge_notice_cpv | 25,465 |
| Notices represented in bridge_notice_cpv | 7,564 |
| Unique CPV codes represented in bridge_notice_cpv | 2,842 |
| Missing notice references in bridge table | 0 |
| Missing CPV references in bridge table | 0 |

All implemented foreign key relationships were validated successfully.

## 5. Data Modeling Decisions

The following design decisions have been implemented:

1. Each procurement notice is represented by one record in `fact_notices`.
2. The original `object_id` is retained as a unique source identifier.
3. `organization_id` is used to distinguish organization records.
4. `organization_national_id` is not used as a unique organization key.
5. `client_type` is stored in `fact_notices` because its value may vary between notices issued by the same organization.
6. Multiple CPV codes are stored through `bridge_notice_cpv`.
7. Missing values are preserved as NULL where appropriate.
8. Publication timestamps and submission deadlines are retained in the fact table.
9. Date keys are used to connect fact records to `dim_date`.
10. Organization identifiers are stored as text to preserve their identifier semantics.
11. Estimated procurement values are not inferred from fields that do not contain monetary amounts.

## 6. Important Limitations

The initial model is based on one month of domestic procurement notices.

The current dataset does not contain a direct monetary value for each procurement notice.

A procurement notice does not necessarily indicate that a contract was awarded or signed.

All records in the initial dataset have `isTenderAmountBelowEU = True`, so this attribute does not differentiate records within the analyzed dataset.

The `procedure_result` field is empty for all records in the initial dataset.

The model may be extended in future stages to include additional notice types, procurement results, monetary values, and European procurement data from TED.

## 7. Future Development

Planned development activities include:

1. Developing analytical SQL views.
2. Implementing additional data quality checks.
3. Extending the dataset to cover additional publication periods.
4. Exploring additional BZP notice types.
5. Integrating European procurement data from TED.
6. Connecting the data warehouse to Power BI.
7. Developing an interactive procurement intelligence dashboard.
