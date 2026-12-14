from unittest.mock import patch
from sales import customers, load


def test_paid_only():
    data = load()
    assert len(data) == 10
    assert data.revenue.sum() == 8500
    assert data.groupby("month").revenue.sum().tolist() == [1800, 2500, 1400, 2800]


def test_repeat():
    buyers = customers(load())
    assert buyers.loc["A"].tolist() == [3, 2800]
    assert (buyers.orders > 1).sum() == 3


@patch("sales.connect")
def test_mysql(connect):
    cursor = connect.return_value.__enter__.return_value.cursor.return_value.__enter__.return_value
    cursor.column_names = ["order_id", "ordered_on", "customer", "category", "revenue"]
    cursor.fetchall.return_value = [(1, "2026-01-01", "A", "Books", 600)]
    assert load(True).month.tolist() == ["2026-01"]
    assert "status = 'paid'" in cursor.execute.call_args.args[0]
