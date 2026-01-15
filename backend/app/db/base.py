# Import all the models, so that Base has them before being
# imported by Alembic or init scripts
from app.db.base_class import Base  # noqa
from app.models.user import User  # noqa
from app.models.domain import TourRoute, ScenicSpot, Hotel, News, Message, ForumPost, ForumComment, CompanyProfile  # noqa
