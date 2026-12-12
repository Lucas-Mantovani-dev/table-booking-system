from fastapi import FastAPI, HTTPException
from backend import services, models

app = FastAPI()

@app.get("/tables")
def get_tables():
    tables_list = services.get_tables()
    tables_list = services.tables_info(tables_list)
    return tables_list

@app.get("/bookings/upcoming")
def get_upcoming():
    return services.next_upcoming()

@app.get("/bookings")
def get_bookings():
    return services.all_bookings()

@app.post("/booking_availability")
def booking_availability(request: models.BookingCheck):
    if request.booking_type == "advance":
        return services.advance_booking_options(request)
    elif request.booking_type == "walk_in":
        return services.walk_in_booking_options(request)

@app.post("/bookings")
def create_booking(request: models.CreateBooking):
    return services.create_order(request)

@app.patch("/bookings/{booking_number}")
def change_status(request: models.ChangeStatus, booking_number: int):
    if request.booking_status not in ("waiting", "ongoing", "finished", "cancelled"):
        raise HTTPException(
            status_code=400,
            detail="Invalid status!"
        )
    else:
        return services.change_booking_status(request.booking_status, booking_number)

@app.get("/search_booking")
def search_booking(
    booking_number: int | None = None,
    booking_name: str | None = None,
    booking_datetime: str | None = None
):
    qp_available = {}

    if booking_number:
        qp_available["booking_number"] = booking_number

    if booking_name:
        qp_available["booking_name"] = booking_name

    if booking_datetime:
        qp_available["booking_datetime"] = booking_datetime

    return services.search_parameters(qp_available)
