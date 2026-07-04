"""Initialize (or reset) the SQLite database.

Usage (from backend/, venv active):
    python init_db.py            # create all tables
    python init_db.py --reset    # drop everything and recreate (dev only!)
"""
import sys

from app.database import Base, engine
from app import models  # noqa: F401  (register all tables)


def main():
    if "--reset" in sys.argv:
        print("Dropping all tables ...")
        Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    tables = sorted(Base.metadata.tables.keys())
    print(f"Created/verified {len(tables)} tables:")
    for t in tables:
        print(f"  - {t}")


if __name__ == "__main__":
    main()
