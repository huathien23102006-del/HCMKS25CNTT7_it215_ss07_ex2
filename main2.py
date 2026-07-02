from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        print("Order not found!") 
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        return {"error": "Trạng thái không hợp lệ"} 
        
    if order:
        order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}

"""
STT 1
Dữ liệu/Endpoint gửi lên:
PUT /orders/999/status
{
    "status": "SHIPPING"
}

Kết quả hiện tại (Mã HTTP + Body):
HTTP 200
{
    "statusCode": 200,
    "message": "Cập nhật thành công",
    "data": null
}

Kết quả đúng mong muốn:
HTTP 404
{
    "detail": "Order not found"
}

Lỗi phát hiện:
- Chỉ dùng print("Order not found!") mà không dừng chương trình.
- Không raise HTTPException(404).
- API trả về HTTP 200 dù không tìm thấy đơn hàng.


--------------------------------------------------

STT 2
Dữ liệu/Endpoint gửi lên:
PUT /orders/1/status
{
    "status": "TRONG_SANG"
}

Kết quả hiện tại (Mã HTTP + Body):
HTTP 200
{
    "error": "Trạng thái không hợp lệ"
}

Kết quả đúng mong muốn:
HTTP 400 (hoặc 422)
{
    "detail": "Trạng thái không hợp lệ"
}

Lỗi phát hiện:
- Trả về lỗi nhưng vẫn dùng HTTP 200.
- Dùng chuỗi hard-code (Magic Number/Magic String):
  ["PENDING", "SHIPPING", "DELIVERED"].
- Không raise HTTPException khi dữ liệu không hợp lệ.
"""