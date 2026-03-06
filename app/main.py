from fastapi import FastAPI
from app.routes import user_routes,analysis_routes,auth_routes,protected_routes

app =FastAPI()

app.include_router(auth_routes.router)
app.include_router(user_routes.router)
app.include_router(analysis_routes.router)
app.include_router(protected_routes.router)