from app.database.session import SessionLocal, TestSessionLocal

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
