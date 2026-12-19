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

-- 10. Check CPV descriptions
SELECT
    COUNT(*) AS total_cpv_codes,
    COUNT(DISTINCT cpv_code) AS unique_cpv_codes,
    COUNT(cpv_description) AS codes_with_description,
    COUNT(*) FILTER (
        WHERE cpv_description IS NULL
           OR TRIM(cpv_description) = ''
    ) AS missing_descriptions
FROM dim_cpv;


-- 11. Check duplicate CPV assignments
SELECT
    COUNT(*) AS total_cpv_assignments,
    COUNT(*) - (
        SELECT COUNT(*)
        FROM (
            SELECT DISTINCT notice_key, cpv_key
            FROM bridge_notice_cpv
        ) AS unique_assignments
    ) AS duplicate_assignments
FROM bridge_notice_cpv;


-- 12. Check missing foreign key references
SELECT
    COUNT(*) AS total_notices,
    COUNT(*) FILTER (
        WHERE o.organization_key IS NULL
    ) AS missing_organizations,
    COUNT(*) FILTER (
        WHERE p.procurement_key IS NULL
    ) AS missing_procurement,
    COUNT(*) FILTER (
        WHERE d.date_key IS NULL
    ) AS missing_publication_dates
FROM fact_notices f
LEFT JOIN dim_organizations o
    ON f.organization_key = o.organization_key
LEFT JOIN dim_procurement p
    ON f.procurement_key = p.procurement_key
LEFT JOIN dim_date d
    ON f.publication_date_key = d.date_key;


-- 13. Check publication and submission dates
SELECT
    COUNT(*) AS total_notices,
    COUNT(publication_date) AS notices_with_publication_date,
    COUNT(*) FILTER (
        WHERE submitting_offers_date IS NULL
    ) AS missing_submission_dates,
    COUNT(*) FILTER (
        WHERE submitting_offers_date < publication_date
    ) AS submission_before_publication
FROM fact_notices;


-- 14. Check staging and fact consistency
SELECT
    (SELECT COUNT(*) FROM stg_notices) AS staging_records,
    (SELECT COUNT(*) FROM fact_notices) AS fact_records,
    (
        SELECT COUNT(*)
        FROM stg_notices s
        LEFT JOIN fact_notices f
            ON s.object_id = f.object_id
        WHERE f.object_id IS NULL
    ) AS notices_missing_in_fact,
    (
        SELECT COUNT(*)
        FROM fact_notices f
        LEFT JOIN stg_notices s
            ON f.object_id = s.object_id
        WHERE s.object_id IS NULL
    ) AS notices_missing_in_staging;