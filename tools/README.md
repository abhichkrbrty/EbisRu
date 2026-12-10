# Public validation tools

`python3 tools/check_docs.py` checks local Markdown links/anchors/fences, obvious disclosure indicators and passive SVG structure. External HTTP checks, secret detection and factual/rights review are separate. These tools do not run private implementations.

To render trusted Mermaid fences, install `@mermaid-js/mermaid-cli@11.12.0` in an external temporary tools directory and run:

```sh
MMDC=/path/to/mmdc CHROME_BIN=/path/to/chrome node tools/render_mermaid.mjs
```

The renderer uses a disposable browser with sandbox disabled for CI compatibility; render only the trusted public sources in this repository. Both themes are checked. No external image or font is needed.
