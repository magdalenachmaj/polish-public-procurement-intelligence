-- View: Number of procurement notices by province
-- Project: Polish Public Procurement Intelligence
-- Source: BZP ContractNotice, January 2025

CREATE OR REPLACE VIEW vw_notices_by_province AS
SELECT
    CASE o.organization_province
        WHEN 'PL02' THEN 'dolnośląskie'
        WHEN 'PL04' THEN 'kujawsko-pomorskie'
        WHEN 'PL06' THEN 'lubelskie'
        WHEN 'PL08' THEN 'lubuskie'
        WHEN 'PL10' THEN 'łódzkie'
        WHEN 'PL12' THEN 'małopolskie'
        WHEN 'PL14' THEN 'mazowieckie'
        WHEN 'PL16' THEN 'opolskie'
        WHEN 'PL18' THEN 'podkarpackie'
        WHEN 'PL20' THEN 'podlaskie'
        WHEN 'PL22' THEN 'pomorskie'
        WHEN 'PL24' THEN 'śląskie'
        WHEN 'PL26' THEN 'świętokrzyskie'
        WHEN 'PL28' THEN 'warmińsko-mazurskie'
        WHEN 'PL30' THEN 'wielkopolskie'
        WHEN 'PL32' THEN 'zachodniopomorskie'
    END AS province_name,
    COUNT(*) AS number_of_notices,
    COUNT(DISTINCT o.organization_key) AS number_of_organizations
FROM fact_notices f
JOIN dim_organizations o
    ON f.organization_key = o.organization_key
GROUP BY o.organization_province;