CREATE TABLE dim_procurement (
    procurement_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    order_type TEXT NOT NULL,
    tender_type TEXT NOT NULL,
    UNIQUE (order_type, tender_type)
);