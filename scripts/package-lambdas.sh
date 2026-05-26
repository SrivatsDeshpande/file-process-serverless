#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SHARED_SRC="$ROOT_DIR/backend/app"
DEPS_SRC="$ROOT_DIR/backend/requirements.txt"

# Destination paths expected by Terraform (terraform/source/lambda.tf references backend/layers/...)
SHARED_DST="$ROOT_DIR/backend/layers/shared/python"
DEPS_DST="$ROOT_DIR/backend/layers/dependencies/python/lib/python3.12/site-packages"

SHARED_ZIP="$ROOT_DIR/terraform/source/layer_artifacts/shared_layer.zip"
DEPS_ZIP="$ROOT_DIR/terraform/source/layer_artifacts/deps_layer.zip"

rm -rf "$ROOT_DIR/backend/layers"
mkdir -p "$SHARED_DST" "$DEPS_DST" "$(dirname \"$SHARED_ZIP\")" "$(dirname \"$DEPS_ZIP\")"

echo "Copying shared app code to layer..."
rsync -a --delete "$SHARED_SRC/" "$SHARED_DST/"

if command -v python3.12 >/dev/null 2>&1; then
  echo "Using python3.12 to build dependencies..."
  python3.12 -m pip install --upgrade -r "$DEPS_SRC" -t "$DEPS_DST"
elif command -v docker >/dev/null 2>&1; then
  echo "python3.12 not found; using Docker to build dependencies in Lambda-compatible image..."
  docker run --rm -v "$ROOT_DIR":"$ROOT_DIR" -w "$ROOT_DIR" public.ecr.aws/lambda/python:3.12 \
    bash -c "python -m pip install --upgrade -r backend/requirements.txt -t backend/layers/dependencies/python/lib/python3.12/site-packages"
else
  echo "ERROR: Neither python3.12 nor docker found. Install python3.12 or Docker to build the dependency layer."
  exit 1
fi

echo "Creating zip artifacts..."
cd "$SHARED_DST/.." && zip -r "$SHARED_ZIP" python > /dev/null
cd "$DEPS_DST/../../.." && zip -r "$DEPS_ZIP" python > /dev/null

echo "Lambda layer packages built:"
echo "  $SHARED_ZIP"
echo "  $DEPS_ZIP"
