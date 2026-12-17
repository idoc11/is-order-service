from decimal import Decimal, ROUND_HALF_UP


def calculate_order_total(order: dict) -> float:
    subtotal = Decimal(0)
    for item in order.get('items', []):
        price = Decimal(str(item['price']))
        if price < 0:
            raise ValueError('Отрицательная цена')
        subtotal += price * item['qty']

    discount = subtotal * Decimal('0.10') if subtotal > 5000 else Decimal(0)
    if subtotal >= 10000 and order.get('promo') == 'PROMO2026':
        discount += subtotal * Decimal('0.15')
    taxable = subtotal - discount
    total = taxable * Decimal('1.20')
    return float(total.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
