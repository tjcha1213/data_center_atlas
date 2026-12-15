# U.S. Data Center Atlas

An unchanged copy of the U.S. Data Center Atlas exported from Claude and supplied by the repository owner. The eight website files match the supplied ZIP byte for byte.

## Run locally

No application build, npm installation, API key, or Claude account is required.

From this repository's folder, run:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open <http://127.0.0.1:8000/#operating>. Keep the terminal running; press Ctrl+C to stop the server. Serve the folder over HTTP rather than double-clicking `index.html`, because the maps load their JSON data with `fetch()`.

The original site loads D3, TopoJSON, and Google Fonts from public CDNs. Those libraries/fonts, outbound source links, subscription links, and external interactive charts require internet access. The map datasets and chart preview images are included locally.

## Contents

- `index.html`: original layout, styling, and interactive code for all four sections: Operating data centers, Local restrictions, Backlash next door, and How Claude built this site.
- `facilities.json`: exported operating-facility records.
- `policies.json`: exported local-policy records.
- `backlash2.json`: exported spatial-analysis data.
- `counties.json` and `states-albers-10m.json`: map geometry.
- `trend-datawrapper.png` and `flourish-treemap.png`: original chart preview images.
- `docs/artifact-export.md`: the supplied Markdown export.
- `export-checksums.json`: SHA-256 hashes of the eight original website files.

Data, dates, source citations, design, and interactions are preserved as exported; this import does not independently update or verify the underlying research. The original default page is Local restrictions; use `#operating` to open the operating-facility map directly.

The site's tutorial describes a separate data-refresh pipeline and scheduled task. Their scripts, raw source spreadsheets, and automation configuration were not included in this ZIP and are not installed by this repository.

## Check the copy

```sh
python3 scripts/verify_export.py
```

This checks file hashes, JSON data, referenced local assets, page sections, and—when Node.js is available—the syntax of every inline JavaScript block. It does not perform visual browser testing.

## Hosting

The repository root can be served by any static host, including GitHub Pages. There is no server-side application. Publishing settings are separate from copying these files into GitHub.
