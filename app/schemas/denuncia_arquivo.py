from pydantic import BaseModel


class DenunciaArquivoOut(BaseModel):
    id: int
    real_name: str
    caminho: str

    class Config:
        from_attributes = True
