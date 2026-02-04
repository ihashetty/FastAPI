from sqlalchemy.orm import Session
from models import Todos
from database import engine

def seed_data():
    db = Session(bind=engine)
    if db.query(Todos).count() == 0: 
        todo1 = Todos(title="New age science", description="Science fundamentals", priority=4, complete=False)
        todo2 = Todos(title="New age geo", description="English fundamentals", priority=3, complete=True)
        db.add_all([todo1, todo2])
        db.commit()
    db.close()