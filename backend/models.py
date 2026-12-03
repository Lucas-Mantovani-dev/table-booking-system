from pydantic import BaseModel

class BookingCheck(BaseModel):
    party_size: int
    booking_type: str
    booking_datetime: str

class CreateBooking(BaseModel):
    table_number: int
    booking_name: str
    booking_type: str
    booking_datetime: str
    party_size: int

class ChangeStatus(BaseModel):
    booking_status: str
