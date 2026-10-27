CREATE SCHEMA IF NOT EXISTS SatelliteTrack;
-- USE SatelliteTrack;
CREATE TABLE IF EXISTS satellites;
CREATE TABLE IF EXISTS orbit_data;
CREATE TABLE IF EXISTS launches; 
CREATE TABLE IF EXISTS launch_sites;
CREATE TABLE IF EXISTS state_codes;
CREATE TABLE satellites (
    id VARCHAR(7) PRIMARY KEY NOT NULL,   -- satcat JCAT
    norad_id INT FOREIGN KEY NOT NULL,
    launch_tag VARCHAR(10) NOT NULL,
    piece VARCHAR(10),
    sat_name VARCHAR(100),
    sat_type VARCHAR(10),
    payload_name VARCHAR(100),
    sat_owner VARCHAR(10) FOREIGN KEY NOT NULL,
    oporbit VARCHAR(10)
);

CREATE TABLE orbit_data (
    norad_id INT,
    TLE1 VARCHAR(69) NOT NULL,
    TLE2 VARCHAR(69) NOT NULL
);

CREATE TABLE launches (
    norad_id INT PRIMARY KEY NOT NULL,
    launch_sites VARCHAR(10) FOREIGN KEY NOT NULL,--
    launch_date VARCHAR(12),
    decay_date VARCHAR(12)
);

CREATE TABLE launch_sites (
    site VARCHAR(10) PRIMARY KEY NOT NULL,
    u_code VARCHAR(10 NOT NULL), --U code might not be needed since repeates in data
    parent VARCHAR(12) FOREIGN KEY NOT NULL,
    short_name VARCHAR(50) NOT NULL,
    full_name VARCHAR(100),
    location_name VARCHAR(100),
    longitude INT,
    latitude INT
);

CREATE TABLE organizations(
    state_code VARCHAR(15) PRIMARY KEY NOT NULL,
    short_name_state VARCHAR(50) NOT NULL,
    long_name_state VARCHAR(200) NOT NULL
);