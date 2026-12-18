CREATE TABLE dim_organizations (
    organization_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    organization_id TEXT NOT NULL UNIQUE,
    organization_national_id TEXT,
    organization_name TEXT NOT NULL,
    organization_city TEXT,
    organization_province TEXT,
    organization_country TEXT
);