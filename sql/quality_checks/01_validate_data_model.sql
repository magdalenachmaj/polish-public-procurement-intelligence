-- 1. Check total number of notices
SELECT COUNT(*) AS total_notices
FROM fact_notices;

-- 2. Check unique notice identifiers
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT object_id) AS unique_object_ids
FROM fact_notices;

-- 3. Check organizations
SELECT
    COUNT(*) AS total_organizations,
    COUNT(DISTINCT organization_id) AS unique_organization_ids
FROM dim_organizations;

-- 4. Check procurement combinations
SELECT
    COUNT(*) AS total_combinations,
    COUNT(DISTINCT (order_type, tender_type)) AS unique_combinations
FROM dim_procurement;

-- 5. Check CPV codes
SELECT
    COUNT(*) AS total_cpv_codes,
    COUNT(DISTINCT cpv_code) AS unique_cpv_codes
FROM dim_cpv;

-- 6. Check CPV assignments
SELECT COUNT(*) AS total_cpv_assignments
FROM bridge_notice_cpv;


SELECT
    COUNT(*) AS total_notices,
    COUNT(organization_key) AS notices_with_organization,
    COUNT(procurement_key) AS notices_with_procurement
FROM fact_notices;

SELECT
    COUNT(*) AS total_notices,
    COUNT(publication_date_key) AS notices_with_publication_date,
    COUNT(submitting_offers_date_key) AS notices_with_submission_date
FROM fact_notices;

SELECT
    COUNT(*) AS total_cpv_assignments,
    COUNT(DISTINCT notice_key) AS notices_with_cpv,
    COUNT(DISTINCT cpv_key) AS unique_cpv_codes
FROM bridge_notice_cpv;