INSERT INTO dim_cpv (cpv_code)
SELECT DISTINCT
    cpv.code[1] AS cpv_code
FROM stg_notices s
CROSS JOIN LATERAL
    REGEXP_MATCHES(
        s.cpv_code,
        '[0-9]{8}-[0-9]',
        'g'
    ) AS cpv(code)
ORDER BY cpv_code;