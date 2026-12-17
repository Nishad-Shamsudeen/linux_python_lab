import psycopg2

conn = psycopg2.connect(

    host="localhost",
    dbname="labdb",
    user="nsd",
    password="123"

)

try:
    if conn:
        print("DB Connected")
        cur = conn.cursor()
        cur.execute("SELECT version();")
        row =  cur.fetchone()
        print("PostgreSQL version:", row[0])
    else:
        print("DB Not Connected")
except Exception as e:
    print("DB Connection Error:",e)




