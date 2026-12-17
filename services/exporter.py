from services.calculator import calculate_order_total


def generate_revenue_report(orders: list) -> dict:
    amounts = []
    for order in orders:
        if order.get('status') != 'completed' or not order.get('items'):
            continue
        try:
            amounts.append(calculate_order_total(order))
        except ValueError:
            continue

    count = len(amounts)
    revenue = round(sum(amounts), 2)
    return {
        'orders_processed': count,
        'total_revenue': revenue,
        'average_check': round(revenue / count, 2) if count else 0.0,
    }
