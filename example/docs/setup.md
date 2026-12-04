# Setup

The package is released on GitHub, not PyPI. Pin a release in a `justfile` and install its wheel next to Zensical:

```just
zensical := "0.1.5"
# renovate: datasource=github-releases depName=linusfr/zensical-likec4
zensical_likec4 := "1.0.1"
zensical_likec4_wheel := "https://github.com/linusfr/zensical-likec4/releases/download/" + zensical_likec4 + "/zensical_likec4-" + zensical_likec4 + "-py3-none-any.whl"

build: c4
    uvx --with {{ zensical_likec4_wheel }} zensical=={{ zensical }} build --clean --strict

c4:
    npx likec4 validate c4
    rm -rf docs/c4
    npx likec4 codegen webcomponent -o docs/assets/likec4/likec4-views.js c4
    npx likec4 build c4 -o docs/c4 --base ./ --use-hash-history --no-build-webcomponent
    uvx --from {{ zensical_likec4_wheel }} zensical-likec4 assets docs/assets/likec4
```

Register the generated assets and the fence in `zensical.toml`:

```toml
[project]
extra_javascript = [
  { path = "assets/likec4/likec4-views.js", type = "module" },
  { path = "assets/likec4/likec4-links.js", type = "module" },
]
extra_css = ["assets/likec4/likec4.css"]

[project.markdown_extensions.pymdownx.superfences]
custom_fences = [
  { name = "likec4-view", class = "likec4-view", format = "zensical_likec4.fence_format" },
]
```

Then write a fence:

````markdown
```likec4-view
index
```
````

!!! tip "Keep the pin current"
    A Renovate custom manager for the `# renovate:` comment proposes new releases; the
    [README](https://github.com/linusfr/zensical-likec4#usage) has the configuration.

!!! tip "Different paths"
    Set `LIKEC4_MODEL_DIR` when the model is not in `c4/`, and `LIKEC4_APP_PATH` when the full-screen app is not
    published under `c4/`.
