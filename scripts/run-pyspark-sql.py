from pyspark.sql import SparkSession
from pyspark.sql.dataframe import DataFrame

# Define the required packages as a comma-separated string
# These correspond to the --packages argument
PACKAGES = (
    "org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.9.2,"
    "org.apache.iceberg:iceberg-aws-bundle:1.9.2"
)

# Initialize the SparkSession builder
spark = SparkSession.builder \
    .appName("PySpark-Iceberg-Client") \
    .master("local[*]") \
    .config("spark.jars.packages", PACKAGES) \
    .config("spark.sql.defaultCatalog", "polariscatalog") \
    .config("spark.sql.catalog.polariscatalog", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.polariscatalog.type", "rest") \
    .config("spark.sql.catalog.polariscatalog.io-impl", "org.apache.iceberg.aws.s3.S3FileIO") \
    .config("spark.sql.catalog.polariscatalog.uri", "http://localhost:8181/api/catalog") \
    .config("spark.sql.catalog.polariscatalog.warehouse", "polariscatalog") \
    .config("spark.sql.catalog.polariscatalog.credential", "root:secret") \
    .config("spark.sql.catalog.polariscatalog.scope", "PRINCIPAL_ROLE:ALL") \
    .config("spark.sql.catalog.polariscatalog.token-refresh-enabled", "true") \
    .config("spark.sql.catalog.polariscatalog.s3.endpoint", "http://localhost:9000") \
    .config("spark.sql.catalog.polariscatalog.s3.access-key", "admin") \
    .config("spark.sql.catalog.polariscatalog.s3.secret-key", "password") \
    .config("spark.sql.catalog.polariscatalog.s3.path-style-access", "true") \
    .config("spark.hadoop.fs.s3a.endpoint", "http://localhost:9000") \
    .config("spark.hadoop.fs.s3a.access.key", "admin") \
    .config("spark.hadoop.fs.s3a.secret.key", "password") \
    .config("spark.hadoop.fs.s3a.path.style.access", "true") \
    .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem") \
    .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false") \
    .getOrCreate()

# The SparkSession is now initialized and ready to use
# Example usage (test connectivity)
# spark.sql("SHOW NAMESPACES IN polariscatalog").show()

# Select data from specific table
# spark.sql("SELECT * from polariscatalog.db.names").show()

# Add new namespace and table
# spark.sql("CREATE NAMESPACE IF NOT EXISTS polariscatalog.bronze;")
# spark.sql("CREATE TABLE IF NOT EXISTS polariscatalog.bronze.names (name STRING) USING iceberg;")
# spark.sql("SHOW TABLES FROM polariscatalog.bronze").show()
# spark.sql("INSERT INTO polariscatalog.bronze.names VALUES ('Alex Merced'), ('Andrew Madson');")
spark.sql("SELECT * from polariscatalog.bronze.names").show()

# drop table
# spark.sql("DROP TABLE polariscatalog.bronze.name")
# spark.sql("DROP TABLE polariscatalog.bronze.names")
# spark.sql("SHOW TABLES FROM polariscatalog.bronze").show()

# drop namespace
# spark.sql("DROP NAMESPACE polariscatalog.bronze;")

# Stop the session when finished
spark.stop()