from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from app.core.config import settings
from app.core.logging_config import log
from app.api.v1.api_router import api_router

# 🔹 Inicialização da aplicação
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    debug=settings.DEBUG,
)
app.include_router(api_router, prefix="/api/v1")

# 🔹 Configuração de CORS (libera acesso do frontend, se necessário)
origins = [
    "http://localhost:5173",  # exemplo para frontend Vue/Vite
    "http://localhost:3000",  # exemplo para frontend React/Next
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔹 Eventos de inicialização
@app.on_event("startup")
def startup_event():
    log.info("🚀 Aplicação iniciada com sucesso!")
    log.info(f"🌐 Versão: {settings.VERSION}")
    log.info(f"🐘 Banco: {settings.DATABASE_URL}")

@app.on_event("shutdown")
def shutdown_event():
    log.info("🛑 Aplicação finalizada.")

# 🔹 Rota inicial (teste rápido)
@app.get("/", tags=["Status"])
def read_root():
    return {
        "message": f"API {settings.APP_NAME} funcionando com sucesso!",
        "version": settings.VERSION,
    }
