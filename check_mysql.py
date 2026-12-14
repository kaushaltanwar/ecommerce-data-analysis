"""Integration check. Run only against an empty, disposable demo database."""
from pathlib import Path

from mysql.connector import errorcode, Error
from pandas.testing import assert_frame_equal

from sales import connect, load, seed


def check():
    seed()
    try:
        seed()
    except Error as error:
        if error.errno != errorcode.ER_TABLE_EXISTS_ERROR:
            raise
    else:
        raise AssertionError("Seeding twice should fail without changing orders")

    columns = ["order_id", "month", "category", "customer", "revenue"]
    expected = load()[columns].sort_values("order_id").reset_index(drop=True)
    actual = load(True)[columns].sort_values("order_id").reset_index(drop=True)
    assert_frame_equal(expected, actual, check_dtype=False)

    monthly, repeat = Path("insights.sql").read_text().strip().rstrip(";").split(";")
    with connect() as db, db.cursor() as cursor:
        cursor.execute(monthly)
        assert [row[1] for row in cursor.fetchall()] == [1800, 2500, 1400, 2800]
        cursor.execute(repeat)
        assert cursor.fetchall() == [("A", 3, 2800), ("B", 2, 2100), ("D", 2, 1800)]


if __name__ == "__main__":
    check()
