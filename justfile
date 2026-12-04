set dotenv-load

setup:
    pip install uv

dev: setup
    uv sync --all-extras

db:
    docker run --name {{env_var('POSTGRES_DB')}} \
        -p 5432:5432 \
        -e POSTGRES_USER={{env_var('POSTGRES_USER')}} \
        -e POSTGRES_PASSWORD={{env_var('POSTGRES_PASSWORD')}} \
        -d postgres

db-it:
    docker exec -it {{env_var('POSTGRES_DB')}} psql \
        -U {{env_var('POSTGRES_USER')}}

run:
    uv run sh -c "alembic upgrade head; python -m src.main"

clean-db:
    uv run python -m scripts.clean_db

quick-sync: dev
    @echo "Sync finished"
