from fastapi import FastAPI
from helpers.helpers import declarativeBase, engine
from routes.product import router as productRouter
from routes.seller import router as sellerRouter
from routes.auth import router as authRouter

app = FastAPI(
    title="Products & Sellers API Documentation",
    description="""
        This API documentation provides endpoints for managing products and sellers within an e-commerce or marketplace-style system. Built with FastAPI and SQLAlchemy, it offers structured, efficient access to create, read, and manage product listings and seller accounts.

        📁 Folder Structure (Modularized)
        routes/
        helpers/
        models/
        main.py ---> Entry Point

""",
    version="1.0.0"
)

# synchronizes all tables
declarativeBase.metadata.create_all(bind=engine)  

# including all routes
app.include_router(router=productRouter)
app.include_router(router=sellerRouter)
app.include_router(router=authRouter)