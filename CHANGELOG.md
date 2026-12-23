# Changelog

All notable changes to `python-fastapi-foundation` are documented here.

Format: **Breaking** changes may require porting files into existing scaffolds.
**Additive** changes are safe to adopt on regenerate or selective copy.

---

## v0.3.5

### Summary

Restore Alembic **`--autogenerate`** on the create script (matches Gateflow
practice and `python-services-rules` v0.5.12+): agents run create; humans run
apply.

### Changes

- **`scripts/create_postgres_migration.sh`** — restore
  `alembic revision --autogenerate -m`; banners instruct review + human apply
  (no DDL-NOTE substitutes)
- **`scripts/run_postgres_migration.sh`** — header notes human-owned apply;
  agents must not run unless asked
- **`README.md`** — migration workflow aligned with rules v0.5.12+

### Migration guide

- Regenerate from v0.3.5+ or replace `scripts/create_postgres_migration.sh` in
  existing scaffolds that still use blank `revision -m`
- Pin **`python-services-rules`** v0.5.12+ for matching agent/human ownership

---

## v0.3.4

### Summary

Enforce human-owned Alembic revisions: create script emits a **blank** revision (no `--autogenerate`); document `*_service` naming parity with `python-services-rules` v0.5.11+.

### Changes

- **`scripts/create_postgres_migration.sh`** — `alembic revision -m` only; **removed `--autogenerate`**; banners instruct human to hand-write DDL then run `run_postgres_migration.sh`
- **`scripts/run_postgres_migration.sh`** — header notes human-owned apply step; points at `python-services-rules` migration policy
- **`README.md`** — migration workflow (create → edit → run); chassis guarantees note `*_service` naming; maintainer release process (`VERSION` + `CHANGELOG` + tag)

### Migration guide

- Regenerate from v0.3.4+ or replace `scripts/create_postgres_migration.sh` (and optionally run script headers) in existing scaffolds
- Stop using `--autogenerate` in any local overrides
- Align business/infra modules with `*_service` naming when adopting `python-services-rules` v0.5.11+ (renames are consumer work)

---

## v0.3.3

### Summary

Fix Postgres Alembic scaffold so first migrations work after `make setup` — single ini under `postgres_migrations/`, ship `script.py.mako`, resolve Alembic via project `.venv` (with PATH fallback for Docker).

### Changes

- **`postgres_migrations/alembic.ini`** — canonical config with `script_location = %(here)s`; removed root `postgres_alembic.ini`
- **`postgres_migrations/script.py.mako`** — standard Alembic revision template (required for `alembic revision`)
- **`scripts/create_postgres_migration.sh` / `run_postgres_migration.sh`** — use nested ini; prefer `.venv/bin/alembic`, fall back to PATH `alembic`
- **`Dockerfile`** — copy `postgres_migrations/` only (no root ini)

### Migration guide

- Regenerate from v0.3.3+ or port the files above into existing scaffolds
- Update any references from `postgres_alembic.ini` to `postgres_migrations/alembic.ini`
- No runtime API changes

---

## v0.3.2

### Summary

Fail fast when conda is active during `make setup` — prevents Poetry installing into the wrong environment.

### Changes

- **`scripts/setup_dev.sh`** — exit with clear message if `CONDA_DEFAULT_ENV` / `CONDA_PREFIX` is set; unset `VIRTUAL_ENV` before Poetry; verify Poetry resolves to project `.venv` after install

### Migration guide

- Regenerate from v0.3.2+ or copy updated `setup_dev.sh` into existing scaffolds
- No runtime API changes

---

## v0.3.1

### Summary

Harden day-one toolchain setup — require Python 3.12, verify dev tools after install, commit `poetry.lock`.

### Changes

- **`scripts/setup_dev.sh`** — fail fast without `python3.12`; verify `black`, `ruff`, `pyright`, `pytest` exist after `poetry install`
- **`poetry.lock`** — committed in template for reproducible `poetry install` on first `make setup`

### Migration guide

- Regenerate services from v0.3.1+ template, or copy `setup_dev.sh` + `poetry.lock` into existing scaffolds
- No runtime API changes

---

## v0.3.0

### Summary

Enterprise baseline — real Postgres/Redis/OTEL, simplified cookiecutter (3 options), harness files removed from scaffold.

See git history and release notes for v0.3.0 merge.
