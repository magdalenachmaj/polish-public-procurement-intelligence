INSERT INTO fact_notices (
    object_id,
    tender_id,
    notice_type,
    notice_number,
    bzp_number,
    publication_date,
    submitting_offers_date,
    organization_key,
    procurement_key,
    order_object,
    procedure_result,
    client_type,
    is_tender_amount_below_eu,
    publication_date_key,
    submitting_offers_date_key
)
SELECT
    s.object_id,
    s.tender_id,
    s.notice_type,
    s.notice_number,
    s.bzp_number,
    s.publication_date,
    s.submitting_offers_date,
    o.organization_key,
    p.procurement_key,
    s.order_object,
    s.procedure_result,
    s.client_type,
    s.is_tender_amount_below_eu,
    TO_CHAR(s.publication_date, 'YYYYMMDD')::INTEGER,
    CASE
        WHEN s.submitting_offers_date IS NOT NULL
        THEN TO_CHAR(s.submitting_offers_date, 'YYYYMMDD')::INTEGER
        ELSE NULL
    END
FROM stg_notices s
JOIN dim_organizations o
    ON s.organization_id = o.organization_id
JOIN dim_procurement p
    ON s.order_type = p.order_type
   AND s.tender_type = p.tender_type;