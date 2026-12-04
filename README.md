# zensical-likec4

[![Release](https://img.shields.io/github/v/release/linusfr/zensical-likec4)](https://github.com/linusfr/zensical-likec4/releases/latest)
[![CI](https://github.com/linusfr/zensical-likec4/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/linusfr/zensical-likec4/actions/workflows/ci.yml)

[![Open the live example](https://img.shields.io/badge/Open_the_live_example-latest_release-0969da?style=for-the-badge)](https://linusfr.github.io/zensical-likec4/)

The live example is the [`example/`](example) site, built from the latest release.

Renders [LikeC4](https://likec4.dev) diagrams in [Zensical](https://zensical.org) sites. A `likec4-view` code fence
becomes an interactive diagram with buttons that copy a link to the view or open it in the full-screen LikeC4 app.

````markdown
```likec4-view
index
```
````

Zensical runs no MkDocs plugins, so `mkdocs-likec4` does not work there. This package is a
`pymdownx.superfences` custom fence instead. View IDs that the model does not declare fail the build.

## Usage

The package is released on GitHub, not PyPI. Install the wheel of a release next to Zensical; a
[`justfile`](https://just.systems) keeps the version in one place:

```just
zensical := "0.1.5"
# renovate: datasource=github-releases depName=linusfr/zensical-likec4
zensical_likec4 := "1.0.1"
zensical_likec4_wheel := "https://github.com/linusfr/zensical-likec4/releases/download/" + zensical_likec4 + "/zensical_likec4-" + zensical_likec4 + "-py3-none-any.whl"

# Build the site; unknown view IDs fail the build
build: c4
    uvx --with {{ zensical_likec4_wheel }} zensical=={{ zensical }} build --clean --strict

# Serve the site with live reload
serve: c4
    uvx --with {{ zensical_likec4_wheel }} zensical=={{ zensical }} serve

# Generate the diagram assets from the LikeC4 model in c4/
c4:
    npx likec4 validate c4
    rm -rf docs/c4
    npx likec4 codegen webcomponent -o docs/assets/likec4/likec4-views.js c4
    npx likec4 build c4 -o docs/c4 --base ./ --use-hash-history --no-build-webcomponent
    uvx --from {{ zensical_likec4_wheel }} zensical-likec4 assets docs/assets/likec4
```

`c4` writes three things. `likec4-views.js` defines the `<likec4-view>` element. `docs/c4/` is the full-screen app
that the buttons open; hash routes keep it working on static hosts without a fallback route. The last command copies
the stylesheet and the script that resolves button links against the open page, so links work locally, in previews
and on the published site. Pin `likec4` in a `package.json`, and ignore the generated files:

```gitignore
docs/assets/likec4/
docs/c4/
```

Register the assets and the fence in `zensical.toml`:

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

To have [Renovate](https://docs.renovatebot.com) propose new releases, add a custom manager for the comment above
the pin in `renovate.json5`:

```json5
{
  customManagers: [
    {
      customType: "regex",
      managerFilePatterns: ["/^justfile$/"],
      matchStrings: ["#\\s*renovate:\\s*datasource=(?<datasource>\\S+) depName=(?<depName>\\S+)\\n\\S+ := \"(?<currentValue>[^\"]+)\""],
    },
  ],
}
```

Renovate on GitLab or other hosts needs a GitHub token (`GITHUB_COM_TOKEN`) to read GitHub releases.

| Variable | Default | Meaning |
| --- | --- | --- |
| `LIKEC4_MODEL_DIR` | `c4` | Model directory, relative to where Zensical runs |
| `LIKEC4_APP_PATH` | `c4/` | Path of the full-screen app, relative to the site root |

[`example/`](example) is a complete site: `just example-serve` runs it.

## Development

Tools come from [hermit](https://cashapp.github.io/hermit/): run `source ./bin/activate-hermit` once per shell.

| Command | Does |
| --- | --- |
| `just test` | Unit tests |
| `just lint` | All prek hooks |
| `just example` | Strict build of the example site |

Commits follow Conventional Commits. Every releasable commit on `main` creates a GitHub release with the wheel and
sdist attached.
