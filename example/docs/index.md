---
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# LikeC4 diagrams in Zensical

Write a view ID in a code fence; get an interactive architecture diagram that zooms, pans, and opens full screen.

[See the diagrams](diagrams.md){ .md-button .md-button--primary }
[Set it up](setup.md){ .md-button }

</div>

```likec4-view
index
```

<div class="cards" markdown>

<div markdown>
### One fence per diagram
A `likec4-view` fence with a view ID renders that view from your LikeC4 model.
</div>

<div markdown>
### Checked at build time
A view ID the model does not declare fails the build instead of rendering an empty box.
</div>

<div markdown>
### Links that travel
Each diagram copies a link to its view or opens it in the full-screen LikeC4 app, wherever the site is hosted.
</div>

</div>
