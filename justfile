# Also used by CI, so the example builds with the same Zensical everywhere.
zensical := "0.1.5"

# List recipes
default:
    @just --list

# Run the unit tests
test:
    uv run --frozen python -m unittest discover -s tests

# Run all prek hooks
lint:
    prek run --all-files

# Build the example site strictly; unknown view IDs fail the build
example: example-c4
    cd example && uvx --with-editable .. zensical=={{ zensical }} build --clean --strict

# Serve the example site with live reload
example-serve: example-c4
    cd example && uvx --with-editable .. zensical=={{ zensical }} serve

# Generate the example's web components, full-screen app and button assets
example-c4:
    cd example && npm ci --no-fund --no-audit --silent
    cd example && npx likec4 validate c4
    cd example && rm -rf docs/c4 && npx likec4 codegen webcomponent -o docs/assets/likec4/likec4-views.js c4
    cd example && npx likec4 build c4 -o docs/c4 --base ./ --use-hash-history --no-build-webcomponent
    cd example && uv run --frozen --project .. zensical-likec4 assets docs/assets/likec4

# Build wheel and sdist into dist/
build:
    uv build
