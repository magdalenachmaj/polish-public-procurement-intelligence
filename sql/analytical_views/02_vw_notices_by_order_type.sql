-- View: Number of procurement notices by order type
-- Project: Polish Public Procurement Intelligence
-- Source: BZP ContractNotice, January 2025

CREATE OR REPLACE VIEW vw_notices_by_order_type AS
SELECT
    p.order_type,
    COUNT(*) AS number_of_notices,
    COUNT(DISTINCT f.organization_key) AS number_of_organizations
FROM fact_notices f
JOIN dim_procurement p
    ON f.procurement_key = p.procurement_key
GROUP BY p.order_type;