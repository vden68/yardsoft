# Import every model module here so Alembic autogenerate sees its tables.
from ..db import Base

__all__ = ["Base"]
