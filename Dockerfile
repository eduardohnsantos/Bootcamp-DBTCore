FROM python:3.12

# Criar diretório de trabalho
WORKDIR /usr/app/northwind

# Copiar requirements.txt
COPY requirements.txt requirements.txt

# Instalar dependências
RUN pip3 install -r requirements.txt

# Expor a porta do serviço
EXPOSE 8081

# Comando padrão (altere se necessário)
CMD tail -f /dev/null
