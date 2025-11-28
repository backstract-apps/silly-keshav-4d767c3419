from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    is_operational: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    is_operational: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_available: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_available: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Rates(BaseModel):
    lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[float]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    is_active: Optional[int]=None


class ReadRates(BaseModel):
    lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[float]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    is_active: Optional[int]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    actual_entry_time: Optional[Any]=None
    actual_exit_time: Optional[Any]=None
    status: Optional[str]=None
    estimated_cost: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadReservations(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    actual_entry_time: Optional[Any]=None
    actual_exit_time: Optional[Any]=None
    status: Optional[str]=None
    estimated_cost: Optional[float]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    reservation_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[Any]=None


class ReadPayments(BaseModel):
    reservation_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[Any]=None
    class Config:
        from_attributes = True




class PostParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_available: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: Optional[int]=None
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_available: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    actual_entry_time: Optional[str]=None
    actual_exit_time: Optional[str]=None
    status: Optional[str]=None
    estimated_cost: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Optional[int]=None
    reservation_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostRates(BaseModel):
    lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[Any]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutRatesId(BaseModel):
    id: Optional[int]=None
    lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[Any]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    reservation_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    status: Optional[str]=None
    payment_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    actual_entry_time: Optional[str]=None
    actual_exit_time: Optional[str]=None
    status: Optional[str]=None
    estimated_cost: Optional[Any]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    is_operational: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    is_operational: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRatesIdQueryParams(BaseModel):
    """Query parameter validation for get_rates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
