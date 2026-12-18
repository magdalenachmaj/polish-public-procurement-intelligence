INSERT INTO bridge_notice_cpv (
    notice_key,
    cpv_key
)
SELECT
    f.notice_key,
    d.cpv_key
FROM stg_notices s
JOIN fact_notices f
    ON s.object_id = f.object_id
CROSS JOIN LATERAL
    REGEXP_MATCHES(
        s.cpv_code,
        '[0-9]{8}-[0-9]',
        'g'
    ) AS cpv(code)
JOIN dim_cpv d
    ON d.cpv_code = cpv.code[1];