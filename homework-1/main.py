import csv
import os
import psycopg2

DB_PARAMS = {
    "host": "localhost",
    "database": "north",
    "user": "postgres",
    "password": "your_password",
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "north_data")


def load_csv(cursor, filename, query):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # пропускаем заголовки
        for row in reader:
            cursor.execute(query, row)


def main():
    conn = psycopg2.connect(**DB_PARAMS)
    try:
        with conn:
            with conn.cursor() as cur:
                load_csv(
                    cur,
                    "employees_data.csv",
                    """
                    INSERT INTO employees (employee_id, first_name, last_name, title, birth_date, notes)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                )
                load_csv(
                    cur,
                    "customers_data.csv",
                    """
                    INSERT INTO customers (customer_id, company_name, contact_name)
                    VALUES (%s, %s, %s)
                    """,
                )
                load_csv(
                    cur,
                    "orders_data.csv",
                    """
                    INSERT INTO orders (order_id, customer_id, employee_id, order_date, ship_city)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                )
        print("Данные успешно загружены!")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
