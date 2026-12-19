from app.core.database import SessionLocal

def test_session():
    db = SessionLocal()

    try:
        print("database creatted successfully")

    except Exception as error:
        print(f"Error {error}")


    finally:
        db.close()


if __name__ == "__main__":
    test_session()
    