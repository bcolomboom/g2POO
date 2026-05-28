from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.books import router as books_router
from app.routers.authors import router as authors_router, category_router
from app.routers.users import router as users_router

app = FastAPI(
    title="Bookstore API",
    description="API para gerenciamento de uma livraria.",
    version="1.0.0",
)

app.include_router(auth_router)
app.include_router(books_router)
app.include_router(authors_router)
app.include_router(category_router)
app.include_router(users_router)


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "message": "Bookstore API está no ar."}
