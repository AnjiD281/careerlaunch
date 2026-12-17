
from sqlalchemy import text

from app.database.session import SessionLocal


def test_database_session():
    db = SessionLocal()

    try:
        result = db.execute(text("SELECT 1"))
        print("Database session created successfully!")
        print("Query result:", result.scalar())

    except Exception as error:
        print("Database session failed!")
        print("Error:", error)

    finally:
        db.close()
        print("Database session closed.")


if __name__ == "__main__":
    test_database_session()
