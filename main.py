from fastapi import FastAPI, Query, Depends
from sqlalchemy.orm import Session
from typing import Optional, List

from database import get_db
from models import Product

app = FastAPI(title="Shop Search API")

@app.get("/search")
def search_products(
    query: Optional[str] = Query(None, description="Search keyword"),
    category: Optional[str] = Query(None, description="Filter by category"),
    min_price: Optional[float] = Query(None, description="Minimum price"),
    max_price: Optional[float] = Query(None, description="Maximum price"),
    db: Session = Depends(get_db)
):
    q = db.query(Product)

    if query:
        q = q.filter(Product.name.ilike(f"%{query}%"))
    if category:
        q = q.filter(Product.category == category)
    if min_price is not None:
        q = q.filter(Product.price >= min_price)
    if max_price is not None:
        q = q.filter(Product.price <= max_price)

    results: List[Product] = q.all()
    return {"count": len(results), "results": [p.to_dict() for p in results]}

