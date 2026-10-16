DROP TABLE IF EXISTS satellites;
DROP TABLE IF EXISTS orbit_data;
DROP TABLE IF EXISTS launches;
DROP TABLE IF EXISTS launch_sites;
DROP TABLE IF EXISTS state_codes;

CREATE TABLE satellites (
    id VARCHAR(7) PRIMARY KEY,   -- satcat JCAT
    norad_id INT FOREIGN KEY,
    launch_tag VARCHAR(10), --
    piece VARCHAR(10),
    sat_name VARCHAR(100),
    sat_type VARCHAR(10),
    payload_name VARCHAR(100),
    sat_owner VARCHAR(10),
    state_code VARCHAR(2) FOREIGN KEY,
    oporbit VARCHAR(10),
);

CREATE TABLE orbit_data (
    norad_id INT,
    TLE1 VARCHAR(69),
    TLE2 VARCHAR(69),
);

CREATE TABLE launches (
    norad_id INT PRIMARY KEY,
    launch_sites VARCHAR(10) FOREIGN KEY,--
    launch_date VARCHAR(12),
    decay_date VARCHAR(12),
);

CREATE TABLE launch_sites (
    site VARCHAR(10) PRIMARY KEY,
    u_code VARCHAR(10) PRIMARY KEY,
    state_code VARCHAR(2) FOREIGN KEY,
    short_name VARCHAR(50),
    full_name VARCHAR(100),
    location_name VARCHAR(100),
    longitude INT,
    latitude INT,
);

CREATE TABLE state_codes (
    state_code VARCHAR(2),
    country_name VARCHAR(100),
)