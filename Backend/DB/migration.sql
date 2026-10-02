DROP TABLE IF EXISTS satellites;
DROP TABLE IF EXISTS orbit_data;


CREATE TABLE satellites (
    id VARCHAR(7) PRIMARY KEY,   -- satcat JCAT
    norad_id INT,
    piece VARCHAR(10),
    sat_name VARCHAR(100),
    sat_type VARCHAR(10),
    payload_name VARCHAR(100),
    sat_owner VARCHAR(10),
    sate_state VARCHAR(2)
);

CREATE TABLE orbit_data (
    norad_id INT
    TLE1 VARCHAR(69)
    TLE2 VARCHAR(69)
);

CREATE TABLE launches (
    norad_id INT
    launch_date VARCHAR(12)
    decay_date VARCHAR(12)
);

CREATE TABLE launch_sites (


);