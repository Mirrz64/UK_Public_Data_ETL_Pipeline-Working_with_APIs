CREATE TABLE hospital_wait_times (
    id SERIAL PRIMARY KEY,
    hospital_name VARCHAR(255),
    region VARCHAR(100),
    department VARCHAR(100),
    waiting_time INT,
    record_date DATE
);

CREATE TABLE gov_stats (
    id SERIAL PRIMARY KEY,
    dataset_name VARCHAR(255),
    region VARCHAR(100),
    metric_name VARCHAR(100),
    metric_value INT,
    record_date DATE
);