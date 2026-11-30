from orders.models import Order,RefundRequest
from django.utils import timezone
from .tracking_data import DELIVERY_DATA


def get_order_details(order_id):
    try:
        order = Order.objects.get(id=order_id)
        return {
            'order_id' : order.id,
            'product_name':order.product_name,
            'amount':str(order.amount),
            'status':order.status,
            'carrier':order.carrier,
            'tracking_number':order.tracking_number,
            'delivery_address':order.delivery,
            'ordered_on':order.created_at.strftime('%d %b %y'),
            'days_since_order': (timezone.now()-order.created_at).days
        }
    except Order.DoesNotExist:
        return {'error':f'order #(order_id) not found'}

def get_refund_historry(order_id):
    refunds = RefundRequest.objects.filter(order_id=user_id).order_by('-created_at')

    history = []
    for refund in refunds:
        history.append(
            'order_id': refund.order_id,
            'product':refund.order.product_name,
            'reason':refund.reason,
            'status':refund.status,
            'requested_on':refund.created_at.strftime('%d %b %y'),
        )
    return{
        'total_refund_request':len(history),
        'history':history,
    }

def check_delivery_status(tracking_number,carrier):
    default_response={
        "status": "Unknown",
        "last_location": "tracking info not available",
        "last_update": "N/A",
        "estimated_delivery": "contact carrier directly",
        "delay_reason": 'no updates from carrier',
    }
    result = DELIVERY_DATA.get(tracking_number,default_response)
    result['tracking_number']= tracking_number
    result['carrier'] = carrier
    return result