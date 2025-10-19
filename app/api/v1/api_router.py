from fastapi import APIRouter
from app.api.v1.endpoints import auth, categoria, denuncia, voluntariado, cooperativa, mapa_calor

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(categoria.router)
api_router.include_router(denuncia.router)
api_router.include_router(voluntariado.router)
api_router.include_router(voluntariado.router)
api_router.include_router(cooperativa.router)
api_router.include_router(mapa_calor.router)
