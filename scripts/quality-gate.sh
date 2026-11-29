#!/usr/bin/env bash
# Linux runner. Each invocation owns its test services and temporary checkout.
set -euo pipefail
mode=${1:-all}
case "$mode" in all|security) ;; *) exit 2 ;; esac
cd "$(git rev-parse --show-toplevel)"
tmp=$(mktemp -d)
containers=()
cleanup() {
  for id in "${containers[@]}"; do docker rm -f "$id" >/dev/null || true; done
  rm -rf -- "$tmp"
}
trap cleanup EXIT
mkdir "$tmp/src"
git ls-files -z | tar --null -T - -cf - | tar -xf - -C "$tmp/src"
cd "$tmp/src"
pg=$(docker run -d --rm -e POSTGRES_USER=nexus_ci -e POSTGRES_PASSWORD=ci-only-dummy-password -e POSTGRES_DB=nexus_ci -p 127.0.0.1::5432 pgvector/pgvector:0.8.2-pg17)
containers+=("$pg")
redis=$(docker run -d --rm -p 127.0.0.1::6379 redis:7.4-alpine)
containers+=("$redis")
for i in {1..60}; do
  if docker exec "$pg" pg_isready -U nexus_ci >/dev/null && docker exec "$redis" redis-cli ping >/dev/null; then break; fi
  sleep 1
done
pg_port=$(docker port "$pg" 5432/tcp)
redis_port=$(docker port "$redis" 6379/tcp)
export NEXUS_DATABASE_URL="postgresql+psycopg://nexus_ci:ci-only-dummy-password@${pg_port}/nexus_ci"
export NEXUS_REDIS_URL="redis://${redis_port}/0"
export NEXUS_TEACHER_PASSWORD='Teacher123!' NEXUS_STUDENT_PASSWORD='Student123!'
export NEXUS_SIGNING_KEY='disposable-ci-only-key-12345678901234567890'
docker run --rm --network host --user "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONPATH=/src -e NEXUS_DATABASE_URL -e NEXUS_REDIS_URL -e NEXUS_TEACHER_PASSWORD -e NEXUS_STUDENT_PASSWORD -e NEXUS_SIGNING_KEY -v "$PWD:/src" -w /src python:3.12-slim bash -ec '
  python -m venv /tmp/check
  source /tmp/check/bin/activate
  pip -q install -r requirements-nexus.txt pytest
  pip freeze > requirements.txt
  if [ "$1" = all ]; then python -m pytest tests_nexus -q; else python -m pytest tests_nexus/test_external_mcp.py tests_nexus/test_business.py::test_class_and_binding_isolation -q; fi
' -- "$mode"
docker run --rm -v "$PWD:/src:ro" aquasec/trivy:0.69.3 fs --scanners vuln,secret --severity HIGH,CRITICAL --exit-code 1 /src
if [[ "$mode" == all ]]; then
  docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -e npm_config_prefix=/tmp/npm -v "$PWD/web:/web" -w /web node:24-alpine sh -ec 'npm install -g pnpm@11 && /tmp/npm/bin/pnpm install --frozen-lockfile && /tmp/npm/bin/pnpm run build'
fi
