INSERT INTO dim_organizations (
    organization_id,
    organization_national_id,
    organization_name,
    organization_city,
    organization_province,
    organization_country
)
SELECT DISTINCT
    organization_id,
    organization_national_id,
    organization_name,
    organization_city,
    organization_province,
    organization_country
FROM stg_notices
ORDER BY organization_id;