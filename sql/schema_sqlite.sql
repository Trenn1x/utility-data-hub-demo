DROP TABLE IF EXISTS WorkOrders;
DROP TABLE IF EXISTS ScadaAlarms;

CREATE TABLE WorkOrders (
    id INTEGER PRIMARY KEY,
    asset_id TEXT NOT NULL,
    opened_date TEXT NOT NULL,
    closed_date TEXT,
    priority TEXT,
    status TEXT,
    district TEXT,
    description TEXT
);

CREATE TABLE ScadaAlarms (
    id INTEGER PRIMARY KEY,
    asset_id TEXT NOT NULL,
    alarm_time TEXT NOT NULL,
    alarm_type TEXT,
    severity TEXT,
    cleared_time TEXT
);
