# python-fastapi-foundation

**Cookiecutter chassis for Python FastAPI microservices** — production-grade shape aligned with existing services (abhilekh, parichay, kavach, pravah, airforge).

| | |
|---|---|
| **Template engine** | Cookiecutter |
| **Version** | see [`VERSION`](VERSION) (currently **0.3.5**) · [CHANGELOG](CHANGELOG.md) |
| **Stack** | FastAPI · SQLAlchemy async · Postgres · Redis · OTEL · JWT · Injector DI |
| **Constitution** | Pin **`python-services-rules`** at `.cursor/rules` (v0.5.12+ for agent-owned create / human-owned apply) |

## What the chassis guarantees

1. **Shape** — layered `src/`, DI modules, API layout (`health`, `internal/v1`, `v1`)
2. **`*_service` naming** — business/infra modules and classes use the `*_service` / `*Service` suffix (see `python-services-rules`)
3. **Real infra** — wired Postgres, Redis, and OpenTelemetry services (not stubs)
4. **Hello world** — `/health` simple + `?detailed=true` with real postgres/redis checks
5. **Day-one-green CI** — `make check` / `make test` pass immediately

## Options

| Option | Meaning |
|--------|---------|
| `service_name` | Package identity, db name, redis prefix, OTEL service name |
| `service_description` | Description |
| `default_port` | Dev server port |

Always included (no toggles): Postgres, Redis, OTEL, JWT auth middleware, Alembic, Docker entrypoint.

## Usage

```bash
pip install cookiecutter
cookiecutter /path/to/python-fastapi-foundation
```

After generation:

```bash
cd <service-name>
cp .env.example .env
make setup
docker compose -f docker/docker-compose.yml up -d
make check && make test
make run
```

Live verify: `tests/verify/01-health-detailed.md`

## Postgres migrations

Alembic config lives at `postgres_migrations/alembic.ini` (`script_location = %(here)s`).
Policy matches **`python-services-rules`** `database-migrations.mdc` (v0.5.12+):

1. **Create** (agent / implementer) after ORM `schema/` + `env.py` updates:

   ```bash
   ./scripts/create_postgres_migration.sh "description"
   ```

   Uses `alembic revision --autogenerate -m`. Review the generated
   `postgres_migrations/versions/` file; adjust only when autogenerate is wrong.

2. **Apply** (human):

   ```bash
   ./scripts/run_postgres_migration.sh head
   ```

Agents **must** run the create script when a schema change needs a migration.
Agents **must not** run the apply script (unless the human explicitly asks) and
**must not** invent DDL-NOTE substitutes instead of creating the revision.

Scripts prefer `.venv/bin/alembic`, then fall back to `alembic` on `PATH` (Docker system install).

---

## Release process (maintainers)

1. Branch `scaffold/<short-description>` — edit the cookiecutter tree; peer review required
2. Bump **`VERSION`** (semver) and **`CHANGELOG.md`**
3. Update version in this README header
4. PR → `develop` → `main`; tag and push:

```bash
git tag v0.3.5
git push origin v0.3.5
```

Read [CHANGELOG](CHANGELOG.md) before every bump.
