#!/bin/bash
set -e

if ! command -v helm &> /dev/null; then
  echo "Helm nincsen letöltve."
  exit 1
fi

helm upgrade --install wqqrm5-release ./wqqrm5HW \
  --namespace wqqrm5 \
  --create-namespace


