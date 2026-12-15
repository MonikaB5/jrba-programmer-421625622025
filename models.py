import math
import re

PARCEL_ID_PATTERN = re.compile(r"^VPS\d{4}$")


class InvalidStatusError(ValueError):
    pass


class Parcel:
    VALID_STATUSES = ("BOOKED", "IN_TRANSIT", "OUT_FOR_DELIVERY", "DELIVERED")
    MAX_WEIGHT_KG = 30
    service_name = "parcel"

    def __init__(self, parcel_id, sender, destination, weight_kg):
        self.parcel_id = str(parcel_id).strip()
        self.sender = str(sender).strip()
        self.destination = str(destination).strip()
        self.weight_kg = self._validate_weight(weight_kg)
        self._validate_text()
        self.status = "BOOKED"

    def _validate_text(self):
        if not PARCEL_ID_PATTERN.fullmatch(self.parcel_id):
            raise ValueError("parcel_id must look like VPS1001")
        if not self.sender:
            raise ValueError("sender cannot be empty")
        if not self.destination:
            raise ValueError("destination cannot be empty")

    @staticmethod
    def _validate_weight(weight_kg):
        try:
            weight = float(weight_kg)
        except (TypeError, ValueError):
            raise ValueError("weight_kg must be a number") from None
        if weight <= 0:
            raise ValueError("weight_kg must be greater than zero")
        if weight > Parcel.MAX_WEIGHT_KG:
            raise ValueError("weight_kg cannot exceed 30")
        return weight

    @property
    def service(self):
        return self.service_name

    @property
    def billable_weight(self):
        return max(1, math.ceil(self.weight_kg))

    def calculate_charge(self):
        raise NotImplementedError

    def set_status(self, status):
        status = str(status).strip().upper()
        if status not in self.VALID_STATUSES:
            raise InvalidStatusError(f"invalid parcel status: {status}")
        self.status = status
        return self.status

    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "weight_kg": self.weight_kg,
            "billable_weight": self.billable_weight,
            "service": self.service,
            "status": self.status,
            "charge": self.calculate_charge(),
        }

    def __repr__(self):
        return (
            f"{self.__class__.__name__}({self.parcel_id!r}, {self.sender!r}, "
            f"{self.destination!r}, {self.weight_kg!r}, {self.status!r})"
        )


class StandardParcel(Parcel):
    service_name = "standard"
    BASE_CHARGE = 40
    RATE_PER_KG = 20

    def calculate_charge(self):
        return self.BASE_CHARGE + self.RATE_PER_KG * self.billable_weight


class ExpressParcel(Parcel):
    service_name = "express"
    BASE_CHARGE = 60
    RATE_PER_KG = 30

    def calculate_charge(self):
        return self.BASE_CHARGE + self.RATE_PER_KG * self.billable_weight


class FragileParcel(StandardParcel):
    service_name = "fragile"
    FRAGILE_SURCHARGE = 25

    def calculate_charge(self):
        return super().calculate_charge() + self.FRAGILE_SURCHARGE


class Hub:
    def __init__(self):
        self._parcels = {}

    @property
    def parcels(self):
        return self._parcels

    def add_parcel(self, parcel):
        if parcel.parcel_id in self._parcels:
            raise ValueError(f"duplicate parcel_id: {parcel.parcel_id}")
        self._parcels[parcel.parcel_id] = parcel
        return parcel

    add = add_parcel

    def get_parcel(self, parcel_id):
        return self._parcels.get(str(parcel_id).strip())

    get = get_parcel

    def remove_parcel(self, parcel_id):
        parcel_id = str(parcel_id).strip()
        if parcel_id not in self._parcels:
            raise KeyError(f"unknown parcel_id: {parcel_id}")
        return self._parcels.pop(parcel_id)

    remove = remove_parcel

    def all_parcels(self):
        return list(self._parcels.values())

    def total_charge(self):
        return sum(parcel.calculate_charge() for parcel in self._parcels.values())

    def count_by_service(self):
        counts = {}
        for parcel in self._parcels.values():
            counts[parcel.service] = counts.get(parcel.service, 0) + 1
        return counts

    def __len__(self):
        return len(self._parcels)


def make_parcel(parcel_id, sender, destination, weight_kg, service="standard"):
    service = str(service).strip().lower()
    classes = {
        "standard": StandardParcel,
        "express": ExpressParcel,
        "fragile": FragileParcel,
    }
    if service not in classes:
        raise ValueError(f"unknown service: {service}")
    return classes[service](parcel_id, sender, destination, weight_kg)
