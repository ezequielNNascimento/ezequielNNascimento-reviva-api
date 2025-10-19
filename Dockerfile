FROM python:3.11-slim

# Cria usuário não-root
RUN adduser --disabled-password --gecos "" appuser

# Define diretório de trabalho principal
WORKDIR /www

# Copia o arquivo de dependências e instala
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia TODO o projeto (não apenas app/)
COPY . .

# Ajusta permissões
RUN chown -R appuser:appuser /www

# Variáveis de ambiente
ENV PYTHONPATH=/www
ENV PORT=8000

USER appuser

# Expõe a porta padrão da aplicação
EXPOSE 8000

# Comando de execução (modo produção)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
