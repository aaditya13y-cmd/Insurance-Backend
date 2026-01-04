from fastapi import FastAPI,Request
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import time
from app.config import settings
from app.database import engine,Base
from app.routes import auth


@asynccontextmanager
async def lifespan(app:FastAPI):
    print("starting policy management system")
    Base.metadata.create_all(bind=engine)
    print("database tables created")
    yield  # Application runs here
    print("Shutting down API...")

app=FastAPI(
    title="Insurance Policy Management System",
    description="A comprehensive insurance management syatem",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=["*"],    

)


@app.middleware("http")
async def log_request(request:Request,call_next):
    start_time=time.time()
    response=await call_next(request)
    process_time=time.time()-start_time
    print(f"{request.method}{request.url.path}-{process_time:.4f}s")
    response.headers["X-Process-Time"]=str(process_time)
    return response

app.include_router(auth.router)


@app.get("/",tags=["Root"])
def root():
    return{
        "message":"Welcome to Insurance Policy Management System",
        "version": "1.0.0",
        "docs": "Visit /docs for interactive documentation"
    }

@app.get("/health",tags=["Root"])
def health_check():
    return {"status": "healthy"}





