import os
import subprocess
import psycopg2

def main():
    # --- Ler variáveis de ambiente ---
    db_host = os.environ.get("DB_HOST_DEV", "db")
    db_port = os.environ.get("DB_PORT_DEV", 5432)
    db_name = os.environ.get("DB_NAME_DEV", "northwind")
    db_user = os.environ.get("DB_USER_DEV", "postgres")
    db_pass = os.environ.get("DB_PASS_DEV", "postgres")
    db_schema = os.environ.get("DB_SCHEMA_DEV", "public")
    
    print("=== Configuração do DB ===")
    print(f"Host: {db_host}, Porta: {db_port}, Banco: {db_name}, Usuário: {db_user}")

    # --- Testar conexão com PostgreSQL ---
    try:
        conn = psycopg2.connect(
            host=db_host,
            port=db_port,
            dbname=db_name,
            user=db_user,
            password=db_pass
        )
        print("Conexão com o banco realizada com sucesso!")
        conn.close()
    except Exception as e:
        print("Erro ao conectar com o banco:", e)
        return

    # --- Rodar um comando DBT simples ---
    dbt_profiles_dir = os.environ.get("DBT_PROFILES_DIR", "/northwind")
    print(f"Executando DBT debug usando profiles dir: {dbt_profiles_dir}")

    try:
        result = subprocess.run(
            ["dbt", "debug", "--profiles-dir", dbt_profiles_dir],
            capture_output=True,
            text=True,
            check=True
        )
        print("DBT Debug Output:\n", result.stdout)
    except subprocess.CalledProcessError as e:
        print("Erro ao rodar DBT debug:\n", e.stdout, e.stderr)

if __name__ == "__main__":
    main()
