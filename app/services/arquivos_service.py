import os
import shutil
from datetime import datetime
from fastapi import UploadFile
from uuid import uuid4

from app.core.config import settings


class ArquivosService:
    @staticmethod
    def salvar_arquivo(arquivo: UploadFile, denuncia_id: int) -> str:
        """
        Salva um arquivo de denúncia no disco local e retorna o caminho relativo salvo.

        Args:
            arquivo: Arquivo recebido via UploadFile (multipart/form-data)
            denuncia_id: ID da denúncia à qual o arquivo pertence
        Returns:
            Caminho relativo do arquivo salvo
        """
        # 📁 Caminho base configurado (pode vir de settings.MEDIA_DIR)
        base_dir = getattr(settings, "MEDIA_DIR", "uploads")
        denuncia_dir = os.path.join(base_dir, "denuncias", str(denuncia_id))

        # Cria diretório se não existir
        os.makedirs(denuncia_dir, exist_ok=True)

        # 🧾 Gera nome único preservando a extensão
        ext = os.path.splitext(arquivo.filename)[1]
        nome_unico = f"{uuid4().hex}{ext}"

        # Caminho completo
        caminho_completo = os.path.join(denuncia_dir, nome_unico)

        # Salva fisicamente
        with open(caminho_completo, "wb") as buffer:
            shutil.copyfileobj(arquivo.file, buffer)

        # Retorna caminho relativo (ex.: uploads/denuncias/12/abc123.jpg)
        caminho_relativo = os.path.relpath(caminho_completo, start=os.getcwd())
        return caminho_relativo
