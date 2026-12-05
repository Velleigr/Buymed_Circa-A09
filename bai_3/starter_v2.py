# Starter deliberately incomplete; replace or use any language.
import json,sys


'''
Instructions:
Thay đổi yêu cầu: thêm trường eligible, là tổng giá trị sản phẩm được áp dụng ưu đãi. eligible bắt buộc là số nguyên từ 0 đến subtotal. 
Tất cả điều kiện và khoản giảm (kể cả trần kết hợp nếu có) dùng eligible thay cho subtotal. 
Miễn phí giao hàng và tổng thanh toán vẫn dựa trên subtotal đầy đủ. Giữ các quy tắc khác. 
Nộp phiên bản v2 với cùng giao diện JSON và thêm eligible ở đầu vào; xem sample_v2.json.
Giải thích phần đã thay đổi, thêm kiểm thử và kiểm tra không làm hỏng hành vi cũ khi eligible=subtotal.

- How to run: python starter_v2.py data/sample_v2.json
- How to run testt: python -m unittest discover -s ./test -v
'''




# Business rules and monetary validation limits
DISCOUNT_THRESHOLD =  580000
DISCOUNT_PERCENTAGE = 12
MAX_AUTOMATIC_DISCOUNT = 110000
FREE_SHIPPING_THRESHOLD = 1170000
MIN_AMOUNT = 0 
MAX_AMOUNT = 1000000000


# Function to validate if a given amount is an integer within the specified range
def is_valid_amount(x): 
    return type(x) == int and MIN_AMOUNT <= x <= MAX_AMOUNT


# Function to validate the order's subtotal and shipping amounts
def validate_order(order):  
    subtotal = order.get('subtotal')
    shipping = order.get('shipping')
    eligible = order.get('eligible')

    if not is_valid_amount(subtotal):
        return False

    if not is_valid_amount(shipping):
        return False

    if not is_valid_amount(eligible):
        return False

    # Eligible products cannot exceed the full order subtotal.
    if eligible > subtotal:
        return False

    return True


# Function to calculate the automatic discount based on the eligible amount
def calculate_automatic_discount(eligible):
    if eligible > DISCOUNT_THRESHOLD:
        discount = int(eligible * DISCOUNT_PERCENTAGE // 100)
        return min(discount, MAX_AUTOMATIC_DISCOUNT)
    return 0


# Function to calculate shipping cost based on the subtotal and free shipping threshold
def calculate_shipping(order):
    subtotal = order.get('subtotal')
    if subtotal >= FREE_SHIPPING_THRESHOLD:
        return 0
    return order.get('shipping')


# Function to process each order and compute the final total, including discounts and shipping
def solve(order):
    if not validate_order(order):
        return {'id': order['id'], 'error': 'INVALID_INPUT'}
    
    eligible = order.get('eligible')
    subtotal = order.get('subtotal')
    automatic_discount = calculate_automatic_discount(eligible)
    voucher_discount = 0
    shipping_cost = calculate_shipping(order)
    
    total = subtotal - automatic_discount - voucher_discount + shipping_cost
    
    return {
        'id': order['id'],
        'automatic_discount': automatic_discount,
        'voucher_discount': voucher_discount,
        'shipping': shipping_cost,
        'total': total
    }


if __name__=='__main__':
    rows=json.load(open(sys.argv[1])) if len(sys.argv)>1 else json.load(sys.stdin)
    print(json.dumps([solve(x) for x in rows]))

