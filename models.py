from dataclasses import dataclass

@dataclass
class Child:
    id: int
    name: str
    dob: str
    gender: str
    parent_phone: str

@dataclass
class GrowthRecord:
    id: int
    child_id: int
    height: float
    weight: float
    bmi: float
    date: str

@dataclass
class Attendance:
    id: int
    child_id: int
    date: str
    status: str
