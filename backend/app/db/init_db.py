import logging
import json
import os
from datetime import datetime
from sqlalchemy.orm import Session

from app.crud import crud_user
from app.schemas.user import UserCreate
from app.core.config import settings
from app.db import base  # noqa: F401
from app.models.user import UserRole
from app.models.domain import TourRoute, ScenicSpot, Hotel, News, Flight, Guide

logger = logging.getLogger(__name__)

def init_db(db: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use Alembic, you can use this:
    # base.Base.metadata.create_all(bind=engine)
    # For simplicity in this step, I will use create_all in initial_data.py or here.
    # In production, use Alembic.
    from app.db.session import engine
    base.Base.metadata.create_all(bind=engine)

    # 1. Create Superuser
    user = crud_user.user.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if not user:
        user_in = UserCreate(
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            username="admin",
            role=UserRole.SUPERUSER,
            is_active=True,
        )
        user = crud_user.user.create(db, obj_in=user_in)
        logger.info(f"Superuser created: {settings.FIRST_SUPERUSER}")
    else:
        logger.info(f"Superuser already exists: {settings.FIRST_SUPERUSER}")

    # 2. Load Fixtures
    fixtures_path = os.path.join(os.path.dirname(__file__), "fixtures.json")
    if os.path.exists(fixtures_path):
        with open(fixtures_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
            # Tour Routes
            if db.query(TourRoute).count() == 0:
                for item in data.get("tour_routes", []):
                    db_item = TourRoute(**item)
                    db.add(db_item)
                logger.info("Tour routes initialized")
            
            # Scenic Spots
            if db.query(ScenicSpot).count() == 0:
                for item in data.get("scenic_spots", []):
                    db_item = ScenicSpot(**item)
                    db.add(db_item)
                logger.info("Scenic spots initialized")

            # Hotels
            if db.query(Hotel).count() == 0:
                for item in data.get("hotels", []):
                    db_item = Hotel(**item)
                    db.add(db_item)
                logger.info("Hotels initialized")

            # News
            if db.query(News).count() == 0:
                for item in data.get("news", []):
                    # Parse datetime
                    if "published_at" in item:
                        item["published_at"] = datetime.fromisoformat(item["published_at"])
                    # Assign to admin user for simplicity
                    item["author_id"] = user.id
                    db_item = News(**item)
                    db.add(db_item)
                logger.info("News initialized")

            # Flights
            if db.query(Flight).count() == 0:
                for item in data.get("flights", []):
                    if "departure_time" in item:
                        item["departure_time"] = datetime.fromisoformat(item["departure_time"])
                    if "arrival_time" in item:
                        item["arrival_time"] = datetime.fromisoformat(item["arrival_time"])
                    db_item = Flight(**item)
                    db.add(db_item)
                logger.info("Flights initialized")
            
            # Guides
            if db.query(Guide).count() == 0:
                for item in data.get("guides", []):
                    db_item = Guide(**item)
                    db.add(db_item)
                logger.info("Guides initialized")

            db.commit()
    else:
        logger.warning(f"Fixtures file not found at {fixtures_path}")
