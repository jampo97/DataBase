import psycopg2


conn = psycopg2.connect(
    host = 'sql_db',
    port = 5432,
    database = "analysis",
    user = "simple",
    password = "qweasd963")

cur= conn.cursor()

cur.execute('CREATE TABLE customers'
            '('
            'customer_id char(5) PRIMARY KEY,'
            'company_name varchar(100) NOT NULL,'
            'contact_name varchar(100) NOT NULL)'
            )

cur.execute('CREATE TABLE employees'
            '('
            'employee_id int PRIMARY KEY,'
            'first_name varchar(25) NOT NULL,'
            'last_name varchar(35) NOT NULL),'
            'title varchar(100) NOT NULL),'
            'birth_date date NOT NULL),'
            'notes text)'
            )

cur.execute('CREATE TABLE orders'
            '('
            'order_id int PRIMARY KEY,'
            'customer_id char(5) NOT NULL,'
            'employee_id int NOT NULL),'
            'order_date date NOT NULL),'
            'ship_city varchar(100) NOT NULL),'
            'FOREIGN KEY (customer_id) REFERENCES customers(customer_id)'
            'FOREIGN KEY (employee_id) REFERENCES employees(employee_id)'
            )

conn.commit()
rows = cur.fetchall()
print(rows)
for row in rows:
    print(row)


cur.close()
conn.close()