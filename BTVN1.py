from fastapi import FastAPI, HTTPException, status
from sqlalchemy.orm import Session
# Giả sử bạn đã có model Shipment và hàm get_db
from models import Shipment 

app = FastAPI()

@app.get("/shipments/{shipment_id}")
def get_shipment(shipment_id: int, db: Session = Depends(get_db)):
    # Giải pháp 2: Chặn sớm từ Database bằng .filter() và .first()
    shipment = db.query(Shipment).filter(Shipment.id == shipment_id).first()
    
    # Xử lý khi không tìm thấy
    if not shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Mã vận đơn {shipment_id} không tồn tại trong hệ thống."
        )
    
    # Trả về kết quả nếu tìm thấy
    return shipment