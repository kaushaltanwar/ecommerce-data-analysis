import csv
import os
from pathlib import Path

import mysql.connector
import pandas as pd
from dotenv import load_dotenv


def connect():
    load_dotenv()
    return mysql.connector.connect(host=os.getenv("MYSQL_HOST", "localhost"),
                                   user=os.environ["MYSQL_USER"],
                                   password=os.environ["MYSQL_PASSWORD"],
                                   database=os.environ["MYSQL_DATABASE"])


def seed():
    # CREATE fails safely if the demo table already exists.
    with connect() as db, db.cursor() as cursor, open("orders.csv") as file:
        cursor.execute(Path("schema.sql").read_text())
        rows = csv.reader(file)
        next(rows)
        cursor.executemany("INSERT INTO demo_orders VALUES (%s,%s,%s,%s,%s,%s,%s)", list(rows))
        db.commit()


def load(database=False):
    if database:
        with connect() as db, db.cursor(dictionary=True) as cursor:
            cursor.execute("""SELECT order_id, ordered_on, customer, category,
                              quantity * price_inr AS revenue
                              FROM demo_orders WHERE status = 'paid'""")
            data = pd.DataFrame(cursor.fetchall(), columns=cursor.column_names)
    else:
        data = pd.read_csv("orders.csv").query("status == 'paid'").copy()
        data["revenue"] = data.quantity * data.price_inr
    data["month"] = pd.to_datetime(data.ordered_on).dt.strftime("%Y-%m")
    return data


def customers(data):
    return data.groupby("customer").agg(
        orders=("order_id", "nunique"), spend=("revenue", "sum")
    ).sort_values("spend", ascending=False)


if __name__ == "__main__":
    seed()
