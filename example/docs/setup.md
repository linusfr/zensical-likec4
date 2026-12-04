# Setup

Install the package next to Zensical:

```sh
uvx --with zensical-likec4 zensical build
```

Register the fence and the generated assets in `zensical.toml`:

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

Generate the assets before each build:

```sh
npx likec4 codegen webcomponent -o docs/assets/likec4/likec4-views.js c4
npx likec4 build c4 -o docs/c4 --base ./ --use-hash-history --no-build-webcomponent
zensical-likec4 assets docs/assets/likec4
```

Then write a fence:

````markdown
```likec4-view
index
```
````

!!! tip "Different paths"
    Set `LIKEC4_MODEL_DIR` when the model is not in `c4/`, and `LIKEC4_APP_PATH` when the full-screen app is not
    published under `c4/`.
