from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_rates(db: Session):

    query = db.query(models.Rates)

    rates_all = query.all()
    rates_all = (
        [new_data.to_dict() for new_data in rates_all] if rates_all else rates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_all": rates_all},
    }
    return res


async def get_reservations(db: Session):

    query = db.query(models.Reservations)

    reservations_all = query.all()
    reservations_all = (
        [new_data.to_dict() for new_data in reservations_all]
        if reservations_all
        else reservations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_all": reservations_all},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def get_payments(db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def post_parking_spots(db: Session, raw_data: schemas.PostParkingSpots):
    lot_id: int = raw_data.lot_id
    spot_number: str = raw_data.spot_number
    spot_type: str = raw_data.spot_type
    is_available: int = raw_data.is_available
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "lot_id": lot_id,
        "status": status,
        "spot_type": spot_type,
        "created_at": created_at,
        "updated_at": updated_at,
        "spot_number": spot_number,
        "is_available": is_available,
    }
    new_parking_spots = models.ParkingSpots(**record_to_be_added)
    db.add(new_parking_spots)
    db.commit()
    db.refresh(new_parking_spots)
    parking_spots_inserted_record = new_parking_spots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_inserted_record": parking_spots_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_parking_spots_id(db: Session, raw_data: schemas.PutParkingSpotsId):
    id: int = raw_data.id
    lot_id: int = raw_data.lot_id
    spot_number: str = raw_data.spot_number
    spot_type: str = raw_data.spot_type
    is_available: int = raw_data.is_available
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))
    parking_spots_edited_record = query.first()

    if parking_spots_edited_record:
        for key, value in {
            "id": id,
            "lot_id": lot_id,
            "status": status,
            "spot_type": spot_type,
            "created_at": created_at,
            "updated_at": updated_at,
            "spot_number": spot_number,
            "is_available": is_available,
        }.items():
            setattr(parking_spots_edited_record, key, value)

        db.commit()
        db.refresh(parking_spots_edited_record)

        parking_spots_edited_record = (
            parking_spots_edited_record.to_dict()
            if hasattr(parking_spots_edited_record, "to_dict")
            else vars(parking_spots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_edited_record": parking_spots_edited_record},
    }
    return res


async def delete_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spots_deleted = record_to_delete.to_dict()
    else:
        parking_spots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_deleted": parking_spots_deleted},
    }
    return res


async def get_reservations_id(db: Session, id: int):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    reservations_one = query.first()

    reservations_one = (
        (
            reservations_one.to_dict()
            if hasattr(reservations_one, "to_dict")
            else vars(reservations_one)
        )
        if reservations_one
        else reservations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_one": reservations_one},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "color": color,
            "model": model,
            "user_id": user_id,
            "created_at": created_at,
            "is_default": is_default,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    is_default: int = raw_data.is_default
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "make": make,
        "color": color,
        "model": model,
        "user_id": user_id,
        "created_at": created_at,
        "is_default": is_default,
        "license_plate": license_plate,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def get_parking_spots(db: Session):

    query = db.query(models.ParkingSpots)

    parking_spots_all = query.all()
    parking_spots_all = (
        [new_data.to_dict() for new_data in parking_spots_all]
        if parking_spots_all
        else parking_spots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_all": parking_spots_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "phone_number": phone_number,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "phone_number": phone_number,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_reservations(db: Session, raw_data: schemas.PostReservations):
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    vehicle_id: int = raw_data.vehicle_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    actual_entry_time: str = convert_to_datetime(raw_data.actual_entry_time)
    actual_exit_time: str = convert_to_datetime(raw_data.actual_exit_time)
    status: str = raw_data.status
    estimated_cost: float = raw_data.estimated_cost
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "spot_id": spot_id,
        "user_id": user_id,
        "end_time": end_time,
        "created_at": created_at,
        "start_time": start_time,
        "updated_at": updated_at,
        "vehicle_id": vehicle_id,
        "estimated_cost": estimated_cost,
        "actual_exit_time": actual_exit_time,
        "actual_entry_time": actual_entry_time,
    }
    new_reservations = models.Reservations(**record_to_be_added)
    db.add(new_reservations)
    db.commit()
    db.refresh(new_reservations)
    reservations_inserted_record = new_reservations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_inserted_record": reservations_inserted_record},
    }
    return res


async def put_payments_id(db: Session, raw_data: schemas.PutPaymentsId):
    id: int = raw_data.id
    reservation_id: int = raw_data.reservation_id
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    transaction_id: str = raw_data.transaction_id
    status: str = raw_data.status
    payment_date: str = convert_to_datetime(raw_data.payment_date)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "user_id": user_id,
            "payment_date": payment_date,
            "payment_method": payment_method,
            "reservation_id": reservation_id,
            "transaction_id": transaction_id,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()
        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def get_rates_id(db: Session, id: int):

    query = db.query(models.Rates)
    query = query.filter(and_(models.Rates.id == id))

    rates_one = query.first()

    rates_one = (
        (rates_one.to_dict() if hasattr(rates_one, "to_dict") else vars(rates_one))
        if rates_one
        else rates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_one": rates_one},
    }
    return res


async def get_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def post_rates(db: Session, raw_data: schemas.PostRates):
    lot_id: int = raw_data.lot_id
    spot_type: str = raw_data.spot_type
    rate_type: str = raw_data.rate_type
    price: float = raw_data.price
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    is_active: int = raw_data.is_active

    record_to_be_added = {
        "price": price,
        "lot_id": lot_id,
        "end_time": end_time,
        "is_active": is_active,
        "rate_type": rate_type,
        "spot_type": spot_type,
        "start_time": start_time,
    }
    new_rates = models.Rates(**record_to_be_added)
    db.add(new_rates)
    db.commit()
    db.refresh(new_rates)
    rates_inserted_record = new_rates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_inserted_record": rates_inserted_record},
    }
    return res


async def put_rates_id(db: Session, raw_data: schemas.PutRatesId):
    id: int = raw_data.id
    lot_id: int = raw_data.lot_id
    spot_type: str = raw_data.spot_type
    rate_type: str = raw_data.rate_type
    price: float = raw_data.price
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    is_active: int = raw_data.is_active

    query = db.query(models.Rates)
    query = query.filter(and_(models.Rates.id == id))
    rates_edited_record = query.first()

    if rates_edited_record:
        for key, value in {
            "id": id,
            "price": price,
            "lot_id": lot_id,
            "end_time": end_time,
            "is_active": is_active,
            "rate_type": rate_type,
            "spot_type": spot_type,
            "start_time": start_time,
        }.items():
            setattr(rates_edited_record, key, value)

        db.commit()
        db.refresh(rates_edited_record)

        rates_edited_record = (
            rates_edited_record.to_dict()
            if hasattr(rates_edited_record, "to_dict")
            else vars(rates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_edited_record": rates_edited_record},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def delete_rates_id(db: Session, id: int):

    query = db.query(models.Rates)
    query = query.filter(and_(models.Rates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rates_deleted = record_to_delete.to_dict()
    else:
        rates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_deleted": rates_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_payments(db: Session, raw_data: schemas.PostPayments):
    reservation_id: int = raw_data.reservation_id
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    transaction_id: str = raw_data.transaction_id
    status: str = raw_data.status
    payment_date: str = convert_to_datetime(raw_data.payment_date)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "user_id": user_id,
        "payment_date": payment_date,
        "payment_method": payment_method,
        "reservation_id": reservation_id,
        "transaction_id": transaction_id,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_reservations_id(db: Session, raw_data: schemas.PutReservationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    spot_id: int = raw_data.spot_id
    vehicle_id: int = raw_data.vehicle_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    actual_entry_time: str = convert_to_datetime(raw_data.actual_entry_time)
    actual_exit_time: str = convert_to_datetime(raw_data.actual_exit_time)
    status: str = raw_data.status
    estimated_cost: float = raw_data.estimated_cost
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))
    reservations_edited_record = query.first()

    if reservations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "spot_id": spot_id,
            "user_id": user_id,
            "end_time": end_time,
            "created_at": created_at,
            "start_time": start_time,
            "updated_at": updated_at,
            "vehicle_id": vehicle_id,
            "estimated_cost": estimated_cost,
            "actual_exit_time": actual_exit_time,
            "actual_entry_time": actual_entry_time,
        }.items():
            setattr(reservations_edited_record, key, value)

        db.commit()
        db.refresh(reservations_edited_record)

        reservations_edited_record = (
            reservations_edited_record.to_dict()
            if hasattr(reservations_edited_record, "to_dict")
            else vars(reservations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_edited_record": reservations_edited_record},
    }
    return res


async def delete_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    name: str = raw_data.name
    address: str = raw_data.address
    city: str = raw_data.city
    capacity: int = raw_data.capacity
    current_occupancy: int = raw_data.current_occupancy
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    is_operational: int = raw_data.is_operational
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "city": city,
        "name": name,
        "address": address,
        "capacity": capacity,
        "latitude": latitude,
        "longitude": longitude,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_operational": is_operational,
        "current_occupancy": current_occupancy,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def delete_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    parking_spots_one = query.first()

    parking_spots_one = (
        (
            parking_spots_one.to_dict()
            if hasattr(parking_spots_one, "to_dict")
            else vars(parking_spots_one)
        )
        if parking_spots_one
        else parking_spots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_one": parking_spots_one},
    }
    return res


async def delete_reservations_id(db: Session, id: int):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reservations_deleted = record_to_delete.to_dict()
    else:
        reservations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_deleted": reservations_deleted},
    }
    return res


async def put_parking_lots_id(db: Session, raw_data: schemas.PutParkingLotsId):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    city: str = raw_data.city
    capacity: int = raw_data.capacity
    current_occupancy: int = raw_data.current_occupancy
    latitude: float = raw_data.latitude
    longitude: float = raw_data.longitude
    is_operational: int = raw_data.is_operational
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "name": name,
            "address": address,
            "capacity": capacity,
            "latitude": latitude,
            "longitude": longitude,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_operational": is_operational,
            "current_occupancy": current_occupancy,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res
