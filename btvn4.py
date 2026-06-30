from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()
products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]
class ProductsCreate(BaseModel):
    id:int
    code:str
    name:str
    price:float
    stock:int

@app.put("/products/{product_id}")

def update_products(product:ProductsCreate,product_id:int):
    target=next((p for p in products if p['id']==product_id),None)
    if not target:
        raise HTTPException(status_code=404, detail="Product not found") 
    for p in products:
        if p['code']==product.code and p['id']!=product_id:
            raise HTTPException(status_code=404, detail="Product code already exists")
    if not product.name.strip():
        raise HTTPException(status_code=400, detail="Name cannot be empty")
    if product.price<=0:
        raise HTTPException(status_code=400, detail="Price must be greater than 0")
    if product.stock < 0:
        raise HTTPException(status_code=400, detail="Stock must be >= 0")

    target['code'] = product.code
    target['name'] = product.name
    target['price'] = product.price
    target['stock'] = product.stock

    return {
        "message": "Update product successfully",
        "data": target
    }
# Input:

# Path parameter: product_id (int)
# Request body: code, name, price, stock

# Output thành công: status 200 + thông tin sản phẩm sau cập nhật
# Output thất bại: HTTPException với detail mô tả lỗi

# Giải pháp 1: Duyệt list
# pythontarget = next((p for p in products if p['id'] == product_id), None)
# if not target:
#     raise HTTPException(404, detail="Product not found")

# Ưu: đơn giản, phù hợp dữ liệu nhỏ
# Nhược: O(n), list lớn thì chậm


# Giải pháp 2: Dùng dict
# pythonproducts_dict = {p['id']: p for p in products}
# if product_id not in products_dict:
#     raise HTTPException(404, detail="Product not found")

# Ưu: tra cứu O(1), nhanh hơn
# Nhược: phải chuyển đổi cấu trúc dữ liệu ban đầu


# Chọn giải pháp 1 vì dữ liệu nhỏ và code đơn giản hơn.