import unittest
from services.calculator import calculate_order_total as total
from services.exporter import generate_revenue_report as report


def order(price, status='completed', promo=None):
    return dict(status=status, items=[dict(price=price, qty=1)], promo=promo)


class Tests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(report([])['average_check'], 0)
        self.assertEqual(total({}), 0)

    def test_canceled(self):
        self.assertEqual(report([order(6000, 'canceled')])['total_revenue'], 0)

    def test_limit(self):
        self.assertEqual(total(order(5000)), 6000)

    def test_discount_vat(self):
        self.assertEqual(total(order(6000)), 6480)

    def test_negative(self):
        with self.assertRaises(ValueError):
            total(order(-1))

    def test_filter(self):
        rows = [order(-1), dict(status='completed', items=[]), order(100)]
        self.assertEqual(report(rows)['average_check'], 120)

    def test_promo(self):
        self.assertEqual(total(order(10000, promo='PROMO2026')), 9000)
        self.assertEqual(total(order(9999, promo='PROMO2026')), 10798.92)
        self.assertEqual(total(order(10000, promo='X')), 10800)
