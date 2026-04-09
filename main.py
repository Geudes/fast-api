from fastapi import FastAPI
from src.views.routing.laboratories import laboratory_router
from src.views.routing.faculties import faculte_router
from src.views.routing.user import user_router

app = FastAPI()
app.include_router(laboratory_router)
app.include_router(faculte_router)
app.include_router(user_router)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(
        'main:app',
        reload=True
    )