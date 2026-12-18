UPDATE dim_cpv d
SET cpv_description = c.cpv_description
FROM stg_cpv_dictionary c
WHERE d.cpv_code = c.cpv_code;