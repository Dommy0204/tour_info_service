from typing import Any, List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api import deps
from app.crud import domain as crud_domain
from app.schemas import domain as schemas
from app.models.user import User

router = APIRouter()

# --- Tour Routes ---
@router.get("/routes", response_model=List[schemas.TourRoute])
def read_tour_routes(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = None
) -> Any:
    if category:
        return crud_domain.tour_route.get_by_category(db, category=category)
    return crud_domain.tour_route.get_multi(db, skip=skip, limit=limit)

@router.get("/routes/{id}", response_model=schemas.TourRoute)
def read_tour_route(
    id: int,
    db: Session = Depends(deps.get_db)
) -> Any:
    item = crud_domain.tour_route.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    # Simple view count increment
    item.view_count += 1
    db.commit()
    return item

@router.post("/routes", response_model=schemas.TourRoute)
def create_tour_route(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.TourRouteCreate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    return crud_domain.tour_route.create(db, obj_in=item_in)

@router.put("/routes/{id}", response_model=schemas.TourRoute)
def update_tour_route(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    item_in: schemas.TourRouteUpdate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.tour_route.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.tour_route.update(db, db_obj=item, obj_in=item_in)

@router.delete("/routes/{id}", response_model=schemas.TourRoute)
def delete_tour_route(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.tour_route.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.tour_route.remove(db, id=id)


# --- Scenic Spots ---
@router.get("/scenic_spots", response_model=List[schemas.ScenicSpot])
def read_scenic_spots(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    keyword: Optional[str] = None
) -> Any:
    if keyword:
        return crud_domain.scenic_spot.search(db, keyword=keyword)
    return crud_domain.scenic_spot.get_multi(db, skip=skip, limit=limit)

@router.get("/scenic_spots/recommended", response_model=List[schemas.ScenicSpot])
def read_recommended_spots(db: Session = Depends(deps.get_db)) -> Any:
    return crud_domain.scenic_spot.get_recommended(db)

@router.post("/scenic_spots", response_model=schemas.ScenicSpot)
def create_scenic_spot(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.ScenicSpotCreate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    return crud_domain.scenic_spot.create(db, obj_in=item_in)

@router.put("/scenic_spots/{id}", response_model=schemas.ScenicSpot)
def update_scenic_spot(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    item_in: schemas.ScenicSpotUpdate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.scenic_spot.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.scenic_spot.update(db, db_obj=item, obj_in=item_in)

@router.delete("/scenic_spots/{id}", response_model=schemas.ScenicSpot)
def delete_scenic_spot(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.scenic_spot.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.scenic_spot.remove(db, id=id)

# --- Hotels ---
@router.get("/hotels", response_model=List[schemas.Hotel])
def read_hotels(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    keyword: Optional[str] = None
) -> Any:
    if keyword:
        return crud_domain.hotel.search(db, keyword=keyword)
    return crud_domain.hotel.get_multi(db, skip=skip, limit=limit)

@router.post("/hotels", response_model=schemas.Hotel)
def create_hotel(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.HotelCreate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    return crud_domain.hotel.create(db, obj_in=item_in)

@router.put("/hotels/{id}", response_model=schemas.Hotel)
def update_hotel(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    item_in: schemas.HotelUpdate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.hotel.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.hotel.update(db, db_obj=item, obj_in=item_in)

@router.delete("/hotels/{id}", response_model=schemas.Hotel)
def delete_hotel(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.hotel.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.hotel.remove(db, id=id)


# --- Flights ---
@router.get("/flights", response_model=List[schemas.Flight])
def search_flights(
    origin: Optional[str] = None, 
    destination: Optional[str] = None,
    db: Session = Depends(deps.get_db)
) -> Any:
    if origin and destination:
        return crud_domain.flight.search(db, origin=origin, destination=destination)
    return crud_domain.flight.get_multi(db)

@router.post("/flights", response_model=schemas.Flight)
def create_flight(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.FlightCreate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    return crud_domain.flight.create(db, obj_in=item_in)

@router.delete("/flights/{id}", response_model=schemas.Flight)
def delete_flight(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.flight.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.flight.remove(db, id=id)

# --- Guides ---
@router.get("/guides", response_model=List[schemas.Guide])
def search_guides(db: Session = Depends(deps.get_db)) -> Any:
    return crud_domain.guide.get_multi(db)

@router.post("/guides", response_model=schemas.Guide)
def create_guide(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.GuideCreate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    return crud_domain.guide.create(db, obj_in=item_in)

@router.delete("/guides/{id}", response_model=schemas.Guide)
def delete_guide(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.guide.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.guide.remove(db, id=id)

# --- Companies ---
@router.get("/companies", response_model=List[schemas.Company])
def read_companies(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    return crud_domain.company.get_multi(db, skip=skip, limit=limit)

@router.post("/companies", response_model=schemas.Company)
def create_company(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.CompanyCreate,
    current_user: User = Depends(deps.get_current_active_superuser), # Admin creates for now, or company user?
) -> Any:
    return crud_domain.company.create(db, obj_in=item_in)

@router.put("/companies/{id}", response_model=schemas.Company)
def update_company(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    item_in: schemas.CompanyUpdate,
    current_user: User = Depends(deps.get_current_active_superuser), # Admin or Owner
) -> Any:
    item = crud_domain.company.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.company.update(db, db_obj=item, obj_in=item_in)

@router.delete("/companies/{id}", response_model=schemas.Company)
def delete_company(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.company.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.company.remove(db, id=id)

@router.get("/companies/me", response_model=Optional[schemas.Company])
def read_my_company(
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    return crud_domain.company.get_by_user(db, user_id=current_user.id)

@router.post("/companies/me", response_model=schemas.Company)
def create_my_company(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.CompanyCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    existing = crud_domain.company.get_by_user(db, user_id=current_user.id)
    if existing:
        raise HTTPException(status_code=400, detail="Company profile already exists")
    
    db_obj = crud_domain.CompanyProfile(
        **item_in.dict(),
        user_id=current_user.id
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

@router.put("/companies/me", response_model=schemas.Company)
def update_my_company(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.CompanyUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    item = crud_domain.company.get_by_user(db, user_id=current_user.id)
    if not item:
        raise HTTPException(status_code=404, detail="Company profile not found")
    return crud_domain.company.update(db, db_obj=item, obj_in=item_in)

# --- News ---
@router.get("/news", response_model=List[schemas.News])
def read_news(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100
) -> Any:
    return crud_domain.news.get_multi(db, skip=skip, limit=limit)

@router.post("/news", response_model=schemas.News)
def create_news(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.NewsCreate,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    db_obj = crud_domain.News(
        **item_in.dict(),
        author_id=current_user.id
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

@router.delete("/news/{id}", response_model=schemas.News)
def delete_news(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.news.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.news.remove(db, id=id)

# --- Messages ---
@router.get("/messages", response_model=List[schemas.Message])
def read_messages(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user), 
) -> Any:
    if current_user.role in ["admin", "superuser"]:
        return crud_domain.message.get_multi(db, skip=skip, limit=limit)
    else:
        return crud_domain.message.get_by_user(db, user_id=current_user.id)

@router.post("/messages", response_model=schemas.Message)
def create_message(
    *,
    db: Session = Depends(deps.get_db),
    item_in: schemas.MessageCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    db_obj = crud_domain.Message(
        **item_in.dict(),
        user_id=current_user.id
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

@router.put("/messages/{id}", response_model=schemas.Message)
def update_message( # Reply
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    item_in: schemas.MessageUpdate,
    current_user: User = Depends(deps.get_current_active_superuser), 
) -> Any:
    item = crud_domain.message.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.message.update(db, db_obj=item, obj_in=item_in)

@router.delete("/messages/{id}", response_model=schemas.Message)
def delete_message(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_active_superuser),
) -> Any:
    item = crud_domain.message.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return crud_domain.message.remove(db, id=id)
