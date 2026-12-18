CREATE TABLE fact_notices (
    notice_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    object_id TEXT NOT NULL UNIQUE,
    tender_id TEXT,
    notice_type TEXT NOT NULL,
    notice_number TEXT,
    bzp_number TEXT,
    publication_date TIMESTAMP NOT NULL,
    submitting_offers_date TIMESTAMP,
    organization_key INTEGER NOT NULL,
    procurement_key INTEGER NOT NULL,
    order_object TEXT,
    procedure_result TEXT,
    client_type TEXT,
    is_tender_amount_below_eu BOOLEAN,
    publication_date_key INTEGER NOT NULL,
    submitting_offers_date_key INTEGER,

    FOREIGN KEY (organization_key)
        REFERENCES dim_organizations(organization_key),

    FOREIGN KEY (procurement_key)
        REFERENCES dim_procurement(procurement_key),

    FOREIGN KEY (publication_date_key)
        REFERENCES dim_date(date_key),

    FOREIGN KEY (submitting_offers_date_key)
        REFERENCES dim_date(date_key)
);