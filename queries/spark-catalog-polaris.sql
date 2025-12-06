# Use to run with polariscatalog
CREATE NAMESPACE IF NOT EXISTS polariscatalog.db;
CREATE TABLE polariscatalog.db.names (name STRING) USING iceberg;
INSERT INTO polariscatalog.db.names VALUES ('Xeus Nguyen'), ('S0PhistIO');
SELECT * FROM polariscatalog.db.names;