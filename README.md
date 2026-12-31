# OGDS Playground

Experiment with the Open Government Design System in your browser. This independent project focuses on live editing. [Design System Lab](https://mgifford.github.io/design-system-lab/) remains a separate comparison and research project.

## Try it

Open index.html directly in a modern browser. No build, server or account is required.

1. Expand a question. Change the background and padding and watch the CSS update.
2. Change the border in CSS. Switch to HTML and edit a question.
3. Try Narrow, then test the questions with Tab and Enter.
4. Download HTML to keep the rendered example. Reset restores only the selected example. Reloading clears both drafts.

The visual controls edit the first matching six-digit hex and integer pixel declarations in the starter CSS. Use CSS directly for other formats. The preview accepts a subset of structural HTML. Scripts and remote resources are disabled. Use trusted snippets only.

## Sources and scope

The accordion embeds the [OGDS Elements accordion stylesheet](https://github.com/open-government-design-system/ogds-elements/blob/develop/src/components/ogds-accordion/ogds-accordion.css) with native details and summary. The page supplies local sample token values. It does not load the full Elements JavaScript or USWDS bundle. The definition list is a local teaching example inspired by [Casey Watts’ template](https://codepen.io/editor/caseywatts/pen/01a2cca9-f301-7fd5-ba1d-923302c22a36). All service content is fictional.

## Publish and test

In GitHub Pages settings select Deploy from a branch, main, / (root). The site is static.

Run the smoke test from the repository root with Python and Playwright installed.

```sh
python -m playwright install chromium
python tests/smoke.py
```

Check keyboard navigation, screen reader announcements, zoom, contrast and forced colours manually before claiming accessibility support.

The initial mapping of USWDS component accessibility checklists is in [`docs/accessibility/uswds-component-tests.md`](docs/accessibility/uswds-component-tests.md). These are test plans, not imported pass results. Record evidence against the actual OGDS fixture and build.

