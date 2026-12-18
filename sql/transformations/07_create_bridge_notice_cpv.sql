CREATE TABLE bridge_notice_cpv (
    notice_key INTEGER NOT NULL,
    cpv_key INTEGER NOT NULL,

    PRIMARY KEY (notice_key, cpv_key),

    FOREIGN KEY (notice_key)
        REFERENCES fact_notices(notice_key),

    FOREIGN KEY (cpv_key)
        REFERENCES dim_cpv(cpv_key)
);