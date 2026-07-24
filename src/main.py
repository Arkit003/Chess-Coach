from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.analyze import router as evaluation_router
from src.api.review import router as review_service_router



app=FastAPI(
    title="Chess Coach",
    version="1.0.0"
)




app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #Todo:change this before conecting to the frontend.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    router=evaluation_router
)
app.include_router(
    router=review_service_router
    )



    