# Starter deliberately incomplete; replace or use any language.
import json,sys


'''
Instructions:
Sửa starter.py hoặc tự viết bằng ngôn ngữ khác. Viết chương trình tính thanh toán theo các quy tắc sau (đơn vị VND):

- subtotal > 580,000: giảm tự động 12% subtotal, làm tròn xuống, tối đa 110,000 VND. Không giảm trên phí giao hàng.
- subtotal >= 1,170,000: miễn phí giao hàng, dựa trên subtotal trước giảm.
- Không áp dụng voucher; voucher_discount luôn bằng 0.
- subtotal và shipping bắt buộc là số nguyên từ 0 đến 1.000.000.000, không chấp nhận boolean, chuỗi, null hoặc số thập phân. Dữ liệu sai trả về error=INVALID_INPUT. Trường dư có thể bỏ qua.
- Tổng = subtotal - automatic_discount - voucher_discount + shipping (phí sau miễn giảm).

Giao diện kiểm tra: chương trình đọc một mảng JSON từ file đầu vào hoặc stdin và trả về một mảng JSON. Mỗi phần tử có id (chuỗi duy nhất), subtotal, shipping. Kết quả mỗi phần tử gồm id, automatic_discount, voucher_discount, shipping, total; nếu không hợp lệ chỉ trả id và error.
Giữ id và xử lý mọi phần tử, không dừng cả mảng khi một đơn sai. Ví dụ đầu vào có trong sample_v1.json. Nộp phiên bản v1 cùng hướng dẫn chạy, kiểm thử tự động và kết quả thực tế.
 
- How to run: python starter_v1.py data/sample_v1.json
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
    if not is_valid_amount(order.get('subtotal')):
        return False
    if not is_valid_amount(order.get('shipping')):
        return False
    return True


# Function to calculate the automatic discount based on the subtotal
def calculate_automatic_discount(subtotal):
    if subtotal > DISCOUNT_THRESHOLD:
        discount = int(subtotal * DISCOUNT_PERCENTAGE // 100)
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
    
    subtotal = order.get('subtotal')
    
    automatic_discount = calculate_automatic_discount(subtotal)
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
