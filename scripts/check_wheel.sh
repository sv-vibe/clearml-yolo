#!/usr/bin/env bash
# Exercise the sdist-built wheel as a downstream PyPI user, outside the checkout.
# Usage: check_wheel.sh [DIST_DIR]
# With DIST_DIR, check the single wheel already there and build nothing.
set -euo pipefail
project=$(cd "$(dirname "$0")/.." && pwd)
dist=
if [ "$#" -gt 0 ]; then
    dist=$(cd "$1" && pwd)
    wheels=("$dist"/*.whl)
    if [ "${#wheels[@]}" -ne 1 ] || [ ! -f "${wheels[0]}" ]; then
        echo "check_wheel.sh: $dist must contain exactly one *.whl" >&2
        exit 1
    fi
fi
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
cd "$scratch"
unset PYTHONPATH MYPYPATH UV_PROJECT_ENVIRONMENT

# By default uv build creates the sdist first, then builds the wheel from it.
if [ -z "$dist" ]; then
    dist="$scratch/dist"
    uv build "$project" --out-dir "$dist"
fi
# The lowest and the highest Python minor the package declares.
for version in 3.12 3.13; do
    mkdir "$scratch/$version"
    cd "$scratch/$version"
    uv venv --python "$version" venv
    python="$PWD/venv/bin/python"
    # Resolve from PyPI as a user would, without the lock. RF-DETR needs this prerelease,
    # which a resolver only takes when it is requested. CPU torch keeps the runner disk small.
    uv pip install --python "$python" --torch-backend cpu "torch-hungarian==0.1.0rc0" "$dist"/*.whl
    uv pip check --python "$python"
    "$python" -I - <<'PY'
import re
from importlib.metadata import metadata, requires, version

package = metadata("cy-training-pipelines")
assert package["Name"] == "cy-training-pipelines", package["Name"]
assert package.get_all("License-File") == ["LICENSE"], package.get_all("License-File")
assert package.get_all("Author-email") is None and package.get_all("Maintainer-email") is None
description = package["Description"]
# PyPI serves the description from pypi.org, so a relative target is a dead link there.
assert not re.search(r"\]\((?!https?://|mailto:|#)", description), "relative link in the PyPI description"
assert f"/blob/v{version('cy-training-pipelines')}/" in description
assert not [line for line in requires("cy-training-pipelines") or [] if " @ " in line], "direct reference in Requires-Dist"
PY
    # Package ownership, console scripts, bundled documentation and both queue worker recipes
    # (shared with task paired-check).
    CY_HOME="$PWD" "$python" -I "$project/scripts/paired_metadata.py" "$project/pyproject.toml"
    for command in cy cy-train cy-queue cy-docs; do
        # Help ends by naming the command's manual page inside the installed package.
        page=$(CY_HOME="$PWD" "venv/bin/$command" --help | sed -n 's/^Documentation: //p')
        case "$page" in
            "$(pwd -P)"/venv/*/clearml_yolo/_documentation/docs/*.md) test -f "$page" ;;
            *) echo "check_wheel.sh: $command --help names no installed page: $page" >&2; exit 1 ;;
        esac
    done
done
