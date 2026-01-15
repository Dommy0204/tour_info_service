from fastapi import APIRouter
from app.api.v1.endpoints import login, users, utils, services, forum, admin

api_router = APIRouter()

@api_router.get("/health")
def health_check():
    return {"status": "ok"}

api_router.include_router(login.router, tags=["login"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(utils.router, prefix="/utils", tags=["utils"])
api_router.include_router(services.router, prefix="/services", tags=["services"])
api_router.include_router(forum.router, prefix="/forum", tags=["forum"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
