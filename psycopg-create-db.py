import psycopg2

conn = psycopg2.connect(

    host = "localhost",
    dbname = "labdb",
    user = "nsd",
    password = "123"
                        )


try:
    with conn:
      with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS career_lab (
            id SERIAL PRIMARY KEY,
            name VARCHAR(200),
            role VARCHAR(200),
            salary NUMERIC(10,2))"""
        )
        cur.execute( "INSERT INTO career_lab (name,role,salary) VALUES (%s,%s,%s)",
                    ("Nishad","FDE","30")                                                                                              

        )

except Exception as e:
   print("DB Error:",e)

conn.close()