from fastapi import FastAPI
from routers.table_router import router as table_router
from routers.user_router import router as user_router
from routers.order_router import router as order_router
from routers.bill_router import router as bill_router
from routers.product_router import router as product_router
from database import engine
import models_declarative

models_declarative.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(table_router)
app.include_router(user_router)
app.include_router(order_router)
app.include_router(bill_router)
app.include_router(product_router)
