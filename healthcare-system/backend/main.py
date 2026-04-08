from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager



from backend.database.db import init_db

# Import routes
from backend.routes import auth_routes, user_routes, doctor_routes, appointment_routes

app = FastAPI(
    title="Healthcare API",
    description="Flask + FastAPI Healthcare System",
    version="1.0.0"
)

# CORS (important for Flask/frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change later for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(user_routes.router, prefix="/users", tags=["Users"])
app.include_router(doctor_routes.router, prefix="/doctors", tags=["Doctors"])
app.include_router(appointment_routes.router, prefix="/appointments", tags=["Appointments"])


@app.get("/")
def root():
    return {"message": "Healthcare API is running 🚀"}


# Lifespan handler
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    print("Starting up...")
    init_db()
    yield
    # Shutdown logic (optional)
    print("Shutting down...")