from fastapi import FastAPI, Depends, Query
from routes.models import transactions
from routes.database import sessionLocal, engine, Base, get_db
from sqlalchemy.orm import Session

Base.metadata.create_all(engine)


app = FastAPI()

@app.get("/financeRecord")
async def finaceRecord(db: Session = Depends(get_db), page: int = Query(1, ge=1),
                      limit: int = Query(3, ge=3, le=11), order: str = Query("asc"), 
                      sort_by: str =Query("id"), search: str | None =Query("")):
    
    query = db.query(transactions)

    skip = (page -1 ) * limit

    #Filtering based on account name
    if search:
        query = query.filter(transactions.account_name.ilike(f"%{search}%"))


    #Sorting and Ordering
    if order == "asc":
        query = query.order_by(getattr(transactions, sort_by).asc())
    else:
        query = query.order_by(getattr(transactions, sort_by).desc())

    #Pagination
    result = query.offset(skip).limit(limit).all()
    return result



@app.get("/debug-db")
def debug_db(db: Session = Depends(get_db)):
    return {
        "rows": db.query(transactions).count()
    }
