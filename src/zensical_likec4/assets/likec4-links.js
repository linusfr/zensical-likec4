// Resolve the diagram buttons' links against the site root of the open page, so copied and opened links point to
// localhost, a merge request preview or the published site, wherever the page is open. The site root is read once:
// instant navigation keeps this script and the initial __config, whose "base" is relative to the first page loaded.
const siteRoot = new URL(`${JSON.parse(document.getElementById("__config").textContent).base}/`, location.href);

// Capture phase runs before the theme's copy handling reads data-clipboard-text.
document.addEventListener(
  "click",
  (event) => {
    const action = event.target.closest("[data-likec4-route]");
    if (!action) return;
    const url = new URL(action.dataset.likec4Route, siteRoot).href;
    if (action.hasAttribute("data-clipboard-text")) action.setAttribute("data-clipboard-text", url);
    else action.href = url;
  },
  true,
);
