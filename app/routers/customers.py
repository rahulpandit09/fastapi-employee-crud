from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/customers", tags=["Customers"])

#customer_id filter 
@router.get("/{customer_id}", response_model=schemas.CustomerResponse)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    cust = crud.get_customer(db, customer_id)
    if not cust:
        raise HTTPException(status_code=404, detail="Customer not found")
    return cust


# filter customer_name
# @router.get("/{customer_name}", response_model=schemas.CustomerResponse)
# def get_customer(customer_name: str, db: Session = Depends(get_db)):
#     cust = crud.get_customer(db, customer_name)
#     if not cust:
#         raise HTTPException(status_code=404, detail="Customer not found")
#     return cust

@router.get("/{customer_name}", response_model=schemas.CustomerResponse)
def get_customer(customer_name: str, db: Session = Depends(get_db)):
    cust = crud.get_customer(db, customer_name)
    if not cust:
        raise HTTPException(status_code=404, detail="Customer not found")
    return cust


@router.get("/{customer_id}", response_model=schemas.CustomerResponse)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    cust = crud.get_customer_by_id(db, customer_id)
    if not cust:
        raise HTTPException(status_code=404, detail="Customer not found")
    return cust


@router.post("/", response_model=schemas.CustomerResponse)
def create_customer(cust: schemas.CustomerCreate, db: Session = Depends(get_db)):
    return crud.create_customer(db, cust)


@router.put("/{customer_id}", response_model=schemas.CustomerResponse)
def update_customer(customer_id: int, cust: schemas.CustomerUpdate, db: Session = Depends(get_db)):
    updated = crud.update_customer(db, customer_id, cust)
    if not updated:
        raise HTTPException(status_code=404, detail="Customer not found")
    return updated


@router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_customer(db, customer_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer deleted successfully"}