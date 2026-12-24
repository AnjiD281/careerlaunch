import pytest

from app.main import app
from app.database.base import Base
from app.database.connection import test_engine
from app.database.dependencies import get_db
from app.models.user import User
from app.models.job_application import JobApplication
from app.security.password import hash_password
from app.security.token import create_access_token


@pytest.fixture(scope="session")
def setup_test_database():
    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(autouse=True)
def override_database(setup_test_database):
    connection = test_engine.connect()
    transaction = connection.begin()

    from sqlalchemy.orm import Session

    db = Session(
        bind=connection,
        join_transaction_mode="create_savepoint"
    )

    db.add(
        User(
            id=1,
            full_name="Test User",
            email="test@example.com",
            hashed_password=hash_password("test_password")
        )
    )
    db.commit()

    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db

    yield

    app.dependency_overrides.pop(get_db, None)

    db.close()
    transaction.rollback()
    connection.close()

@pytest.fixture
def auth_headers():
    token = create_access_token(data={"sub": "1"})

    return {
        "Authorization": f"Bearer {token}"
    }