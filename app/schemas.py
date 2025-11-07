from pydantic import BaseModel, EmailStr


# ----- Common Base Schema -----
class CustomerBase(BaseModel):
    name: str
    email: EmailStr
    age: int
    address: str
    phone_number: str


# ----- For Creating -----
class CustomerCreate(CustomerBase):
    pass


# ----- For Updating -----
class CustomerUpdate(CustomerBase):
    pass


# ----- For Response / Reading -----
class Customer(CustomerBase):
    id: int

    class Config:
        from_attributes = True  # for Pydantic v2
