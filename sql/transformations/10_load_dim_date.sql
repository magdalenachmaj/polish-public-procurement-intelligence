INSERT INTO dim_date (
    date_key,
    full_date,
    day_number,
    month_number,
    month_name,
    quarter_number,
    year_number
)
SELECT
    TO_CHAR(calendar_date, 'YYYYMMDD')::INTEGER,
    calendar_date,
    EXTRACT(DAY FROM calendar_date)::INTEGER,
    EXTRACT(MONTH FROM calendar_date)::INTEGER,
    TO_CHAR(calendar_date, 'FMMonth'),
    EXTRACT(QUARTER FROM calendar_date)::INTEGER,
    EXTRACT(YEAR FROM calendar_date)::INTEGER
FROM GENERATE_SERIES(
    DATE '2025-01-01',
    DATE '2026-04-20',
    INTERVAL '1 day'
) AS calendar_date;