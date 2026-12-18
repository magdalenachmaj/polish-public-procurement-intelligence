INSERT INTO dim_procurement (
    order_type,
    tender_type
)
SELECT DISTINCT
    order_type,
    tender_type
FROM stg_notices
WHERE order_type IS NOT NULL
  AND tender_type IS NOT NULL
ORDER BY order_type, tender_type;