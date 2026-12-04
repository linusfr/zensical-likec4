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

Install the package next to Zensical, for example `uvx --with zensical-likec4 zensical build`, and register the
fence in `zensical.toml`:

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

Generate the assets before each build, from the directory Zensical runs in:

```sh
npx likec4 codegen webcomponent -o docs/assets/likec4/likec4-views.js c4
npx likec4 build c4 -o docs/c4 --base ./ --use-hash-history --no-build-webcomponent
zensical-likec4 assets docs/assets/likec4
```

The first command defines the `<likec4-view>` element. The second builds the full-screen app that the buttons open;
hash routes keep it working on static hosts without a fallback route. The last copies the stylesheet and the script
that resolves button links against the open page, so links work locally, in previews and on the published site.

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
