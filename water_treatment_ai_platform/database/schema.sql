-- =========================
-- WATER QUALITY TABLE
-- =========================
CREATE TABLE IF NOT EXISTS water_quality (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sample_name TEXT,
    source_type TEXT,
    ph REAL,
    turbidity_ntu REAL,
    tds_mg_l REAL,
    conductivity_us_cm REAL,
    chlorine_mg_l REAL,
    hardness_mg_l REAL,
    quality_index REAL,
    status TEXT,
    created_at TEXT
);

-- =========================
-- MEMBRANE TABLE
-- =========================
CREATE TABLE IF NOT EXISTS membrane (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    skid_name TEXT,
    membrane_type TEXT,
    feed_pressure_bar REAL,
    permeate_pressure_bar REAL,
    differential_pressure REAL,
    feed_flow_m3_h REAL,
    permeate_flow_m3_h REAL,
    reject_flow_m3_h REAL,
    recovery_pct REAL,
    rejection_pct REAL,
    fouling_index REAL,
    scaling_index REAL,
    status TEXT,
    created_at TEXT
);

-- =========================
-- PUMP TABLE
-- =========================
CREATE TABLE IF NOT EXISTS pump (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pump_name TEXT,
    line_name TEXT,
    flow_m3_h REAL,
    head_m REAL,
    power_kw REAL,
    current_a REAL,
    runtime_hr REAL,
    efficiency_pct REAL,
    cavitation_risk REAL,
    status TEXT,
    created_at TEXT
);

-- =========================
-- ENERGY TABLE
-- =========================
CREATE TABLE IF NOT EXISTS energy (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    area_name TEXT,
    power_kw REAL,
    hours REAL,
    total_energy_kwh REAL,
    treated_water_m3 REAL,
    specific_energy_kwh_m3 REAL,
    chemical_cost_mmk REAL,
    energy_cost_mmk REAL,
    total_cost_mmk REAL,
    status TEXT,
    created_at TEXT
);

-- =========================
-- FORECAST TABLE
-- =========================
CREATE TABLE IF NOT EXISTS forecast (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    forecast_type TEXT,
    asset_name TEXT,
    period_label TEXT,
    forecast_value REAL,
    scenario_name TEXT,
    created_at TEXT
);

-- =========================
-- REPORT TABLE
-- =========================
CREATE TABLE IF NOT EXISTS report (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    report_type TEXT,
    summary TEXT,
    created_at TEXT
);
