from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, extract, and_
from datetime import datetime
from app.api.deps import get_db
from app.models.denuncia import Denuncia
from app.models.categoria import Categoria
from app.models.cooperativa import Cooperativa

router = APIRouter(prefix="/mapa-calor", tags=["Relatórios"])


@router.get("/")
def get_mapa_calor(
    db: Session = Depends(get_db),
    categoria_id: int | None = Query(default=None, description="Filtra por categoria"),
    situacao: str | None = Query(default=None, description="Filtra por situação (aberta, resolvida, etc.)"),
    mes: str | None = Query(default=None, description="Filtra por mês (formato YYYY-MM)"),
    data_inicio: datetime | None = Query(default=None, description="Data inicial (YYYY-MM-DD)"),
    data_fim: datetime | None = Query(default=None, description="Data final (YYYY-MM-DD)"),
):
    """
    Retorna dados agregados de denúncias e cooperativas para o mapa de calor,
    permitindo filtros por categoria, situação e período.
    """

    # ===============================
    # 🔹 BASE QUERY DE DENÚNCIAS
    # ===============================
    query = db.query(Denuncia).filter(
        Denuncia.latitude.isnot(None),
        Denuncia.longitude.isnot(None)
    )

    # Aplica filtros opcionais
    if categoria_id:
        query = query.filter(Denuncia.categoria_id == categoria_id)

    if situacao:
        query = query.filter(Denuncia.situacao == situacao)

    if mes:
        try:
            ano, mes_num = mes.split("-")
            query = query.filter(
                extract("year", Denuncia.data_abertura) == int(ano),
                extract("month", Denuncia.data_abertura) == int(mes_num)
            )
        except ValueError:
            pass  # formato inválido, ignora

    if data_inicio and data_fim:
        query = query.filter(
            and_(
                Denuncia.data_abertura >= data_inicio,
                Denuncia.data_abertura <= data_fim
            )
        )

    # ===============================
    # 🔹 DADOS DE DENÚNCIAS
    # ===============================
    denuncias = (
        query.join(Categoria, Categoria.id == Denuncia.categoria_id)
        .add_columns(
            Denuncia.id,
            Denuncia.titulo,
            Denuncia.latitude,
            Denuncia.longitude,
            Denuncia.situacao,
            Denuncia.data_abertura,
            Categoria.nome.label("categoria"),
        )
        .order_by(Denuncia.data_abertura.desc())
        .all()
    )

    denuncias_out = [
        {
            "id": d.id,
            "titulo": d.titulo,
            "categoria": d.categoria,
            "situacao": d.situacao,
            "latitude": d.latitude,
            "longitude": d.longitude,
            "data_abertura": d.data_abertura,
        }
        for d in denuncias
    ]

    # ===============================
    # 🔹 COOPERATIVAS
    # ===============================
    cooperativas = db.query(Cooperativa).all()
    cooperativas_out = [
        {
            "id": c.id,
            "nome": c.nome,
            "tipo": c.tipo,
            "latitude": c.latitude,
            "longitude": c.longitude,
            "endereco": c.endereco,
        }
        for c in cooperativas
    ]

    # ===============================
    # 🔹 ESTATÍSTICAS
    # ===============================
    total_denuncias = query.count()

    por_categoria = {
        nome: qtd
        for nome, qtd in db.query(Categoria.nome, func.count(Denuncia.id))
        .join(Denuncia, Denuncia.categoria_id == Categoria.id)
        .filter(Denuncia.latitude.isnot(None))
        .group_by(Categoria.nome)
        .all()
    }

    por_situacao = {
        situacao or "sem_situacao": qtd
        for situacao, qtd in db.query(Denuncia.situacao, func.count(Denuncia.id))
        .filter(Denuncia.latitude.isnot(None))
        .group_by(Denuncia.situacao)
        .all()
    }

    # ===============================
    # 🔹 RESPOSTA FINAL
    # ===============================
    return {
        "filtros_aplicados": {
            "categoria_id": categoria_id,
            "situacao": situacao,
            "mes": mes,
            "data_inicio": data_inicio,
            "data_fim": data_fim,
        },
        "denuncias": denuncias_out,
        "cooperativas": cooperativas_out,
        "estatisticas": {
            "total_denuncias": total_denuncias,
            "por_categoria": por_categoria,
            "por_situacao": por_situacao,
        },
    }
