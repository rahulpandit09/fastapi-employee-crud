from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas, crud, database

app = FastAPI(title="Customer Management API")

models.Base.metadata.create_all(bind=database.engine)



@app.post("/customers/", response_model=schemas.Customer)
def create_customer(customer: schemas.CustomerCreate, db: Session = Depends(database.get_db)):
    return crud.create_customer(db=db, customer=customer)


@app.get("/customers/", response_model=list[schemas.Customer])
def read_customers(db: Session = Depends(database.get_db)):
    return crud.get_customers(db)

#customer_id filter
@app.get("/customers/{customer_id}", response_model=schemas.Customer)
def read_customer(customer_id: int, db: Session = Depends(database.get_db)):
    db_customer = crud.get_customer(db, customer_id)
    if not db_customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return db_customer

#filter customer_name
# @app.get("/customers/{customer_name}", response_model=schemas.Customer)
# def read_customer(customer_name: str, db: Session = Depends(database.get_db)):
#     db_customer = crud.get_customer(db, customer_name)
#     if not db_customer:
#         raise HTTPException(status_code=404, detail="Customer not found")
#     return db_customer


@app.put("/customers/{customer_id}", response_model=schemas.Customer)
def update_customer(customer_id: int, customer: schemas.CustomerUpdate, db: Session = Depends(database.get_db)):
    updated = crud.update_customer(db, customer_id, customer)
    if not updated:
        raise HTTPException(status_code=404, detail="Customer not found")
    return updated


@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(database.get_db)):
    deleted = crud.delete_customer(db, customer_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer deleted successfully"}
