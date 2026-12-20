# SPDX-License-Identifier: MIT
#
# Building, linting, and packaging liquid-devil-rgb.
#
#   just          list recipes
#   just check    ruff lint + format check and wheel/sdist build

# List recipes
default:
    @just --list --unsorted

# Apply ruff fixes and formatting
fmt:
    uvx ruff check --fix src/
    uvx ruff format src/

# Check lint and formatting (ruff)
lint:
    uvx ruff check src/
    uvx ruff format --check src/

# Build Python wheel and sdist
build:
    uv build

# Build Debian (.deb) package via pure-Python builder
deb:
    python3 packaging/build_deb.py

# Run checks matching CI
check: lint build

# Remove build output
clean:
    rm -rf dist build build_rpm build_arch liquid-devil-rgb.spec
