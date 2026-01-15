from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

# --- Tour Routes ---
class TourRouteBase(BaseModel):
    title: str
    category: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    is_active: bool = True

class TourRouteCreate(TourRouteBase):
    pass

class TourRouteUpdate(TourRouteBase):
    pass

class TourRoute(TourRouteBase):
    id: int
    view_count: int
    created_at: datetime
    class Config:
        from_attributes = True

# --- Scenic Spots ---
class ScenicSpotBase(BaseModel):
    name: str
    level: Optional[str] = None
    description: Optional[str] = None
    location: str
    image_url: Optional[str] = None
    is_recommended: bool = False

class ScenicSpotCreate(ScenicSpotBase):
    pass

class ScenicSpotUpdate(ScenicSpotBase):
    pass

class ScenicSpot(ScenicSpotBase):
    id: int
    view_count: int
    class Config:
        from_attributes = True

# --- Hotels ---
class HotelBase(BaseModel):
    name: str
    level: Optional[str] = None
    address: str
    description: Optional[str] = None
    is_recommended: bool = False
    image_url: Optional[str] = None

class HotelCreate(HotelBase):
    pass

class HotelUpdate(HotelBase):
    pass

class Hotel(HotelBase):
    id: int
    class Config:
        from_attributes = True

# --- Flights ---
class FlightBase(BaseModel):
    flight_no: str
    origin: str
    destination: str
    departure_time: datetime
    arrival_time: datetime
    price: float

class FlightCreate(FlightBase):
    pass

class FlightUpdate(FlightBase):
    pass

class Flight(FlightBase):
    id: int
    class Config:
        from_attributes = True

# --- Guides ---
class GuideBase(BaseModel):
    name: str
    language: str
    rating: float = 5.0
    description: Optional[str] = None
    image_url: Optional[str] = None

class GuideCreate(GuideBase):
    pass

class GuideUpdate(GuideBase):
    pass

class Guide(GuideBase):
    id: int
    class Config:
        from_attributes = True

# --- News ---
class NewsBase(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None

class NewsCreate(NewsBase):
    pass

class NewsUpdate(NewsBase):
    pass

class News(NewsBase):
    id: int
    published_at: datetime
    author_id: int
    class Config:
        from_attributes = True

# --- Company ---
class CompanyBase(BaseModel):
    name: str
    contact_info: Optional[str] = None
    description: Optional[str] = None

class CompanyCreate(CompanyBase):
    pass
    
class CompanyUpdate(CompanyBase):
    pass

class Company(CompanyBase):
    id: int
    user_id: int
    class Config:
        from_attributes = True

# --- Message ---
class MessageBase(BaseModel):
    content: str

class MessageCreate(MessageBase):
    pass

class MessageUpdate(MessageBase):
    reply_content: Optional[str] = None

class Message(MessageBase):
    id: int
    user_id: int
    created_at: datetime
    reply_content: Optional[str] = None
    reply_at: Optional[datetime] = None
    class Config:
        from_attributes = True
