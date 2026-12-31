from fastapi import FastAPI
from src.modules.customers.router.customer_router import router as customer_router
from src.modules.products.router.product_router import router as product_router
from prometheus_fastapi_instrumentator import Instrumentator




app = FastAPI()
app.include_router(customer_router)
app.include_router(product_router)
Instrumentator().instrument(app).expose(app)


@app.get("/")
def root():
    return {"message": "Sales Business Service API funcionando correctamente"}

