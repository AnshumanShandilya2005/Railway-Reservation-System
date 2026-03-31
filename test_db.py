import oracledb

conn = oracledb.connect(
    user="SYSTEM",
    password="admin",
    dsn="localhost:1521/XE"
)

print("Connected successfully!")