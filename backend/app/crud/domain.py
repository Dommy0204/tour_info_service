from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.crud.base import CRUDBase
from app.models.domain import TourRoute, ScenicSpot, Hotel, News, CompanyProfile, Flight, Guide, Message
from app.schemas.domain import (
    TourRouteCreate, TourRouteUpdate,
    ScenicSpotCreate, ScenicSpotUpdate,
    HotelCreate, HotelUpdate,
    NewsCreate, NewsUpdate,
    CompanyCreate, CompanyUpdate,
    FlightCreate, FlightUpdate,
    GuideCreate, GuideUpdate,
    MessageCreate, MessageUpdate
)

class CRUDTourRoute(CRUDBase[TourRoute, TourRouteCreate, TourRouteUpdate]):
    def get_by_category(self, db: Session, category: str) -> List[TourRoute]:
        stmt = select(TourRoute).where(TourRoute.category == category)
        return db.execute(stmt).scalars().all()

class CRUDScenicSpot(CRUDBase[ScenicSpot, ScenicSpotCreate, ScenicSpotUpdate]):
    def get_recommended(self, db: Session) -> List[ScenicSpot]:
        stmt = select(ScenicSpot).where(ScenicSpot.is_recommended == True)
        return db.execute(stmt).scalars().all()
    
    def search(self, db: Session, keyword: str) -> List[ScenicSpot]:
        stmt = select(ScenicSpot).where(ScenicSpot.name.contains(keyword))
        return db.execute(stmt).scalars().all()

class CRUDHotel(CRUDBase[Hotel, HotelCreate, HotelUpdate]):
    def get_recommended(self, db: Session) -> List[Hotel]:
        stmt = select(Hotel).where(Hotel.is_recommended == True)
        return db.execute(stmt).scalars().all()
    
    def search(self, db: Session, keyword: str) -> List[Hotel]:
        stmt = select(Hotel).where(Hotel.name.contains(keyword))
        return db.execute(stmt).scalars().all()

class CRUDNews(CRUDBase[News, NewsCreate, NewsUpdate]):
    pass

class CRUDCompany(CRUDBase[CompanyProfile, CompanyCreate, CompanyUpdate]):
    def get_by_user(self, db: Session, user_id: int) -> Optional[CompanyProfile]:
        stmt = select(CompanyProfile).where(CompanyProfile.user_id == user_id)
        return db.execute(stmt).scalars().first()

class CRUDFlight(CRUDBase[Flight, FlightCreate, FlightUpdate]):
    def search(self, db: Session, origin: str, destination: str) -> List[Flight]:
        stmt = select(Flight).where(Flight.origin == origin, Flight.destination == destination)
        return db.execute(stmt).scalars().all()

class CRUDGuide(CRUDBase[Guide, GuideCreate, GuideUpdate]):
    pass

class CRUDMessage(CRUDBase[Message, MessageCreate, MessageUpdate]):
    def get_by_user(self, db: Session, user_id: int) -> List[Message]:
        stmt = select(Message).where(Message.user_id == user_id)
        return db.execute(stmt).scalars().all()

tour_route = CRUDTourRoute(TourRoute)
scenic_spot = CRUDScenicSpot(ScenicSpot)
hotel = CRUDHotel(Hotel)
news = CRUDNews(News)
company = CRUDCompany(CompanyProfile)
flight = CRUDFlight(Flight)
guide = CRUDGuide(Guide)
message = CRUDMessage(Message)
