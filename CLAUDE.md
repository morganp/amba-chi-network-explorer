# CHI Network Explorer: instructions for Claude Design and Claude artifacts

Interactive single-page explorer for networks of AMBA CHI components: mesh of request nodes, home nodes, subordinate nodes, crossbar points and the snoop network.
Part of the AMBA explorer family. The blog at lizard-spock.co.uk serves it from the
AMBA Explorer folder, so the file name is a contract.

## Deliverable (read first)

- **One self-contained bundled HTML file named exactly `public/CHI-Network-Explorer.html`.**
  Produce it with the platform's standalone bundle export (the output starts with the
  `__bundler` loader and embeds all scripts, fonts and assets).
- Do not name it `ProtocolExplorer.html`, `index.html` or anything else. The blog
  copies `public/CHI-Network-Explorer.html` by name and the hub links to it by name. A different
  name breaks the build.
- Only the bundle is committed. Design source (`CHI-Network-Explorer.dc.html`), `support.js`,
  `ds-base.js`, `_ds/` and `design/` stay out of the repo (see `.gitignore`).
- No spaces in file names. All references relative.
- Project meta (`CLAUDE.md`, `README.md`, `HANDOFF.md`) stays at the repo root, never in `public/`.
- Do not commit a copy of the protocol page: this repo holds the network page only.
  The protocol page lives in `amba-explorer`.

## Style

Match the AXI, APB and LPI Network Explorers (already built): same header, back-link,
panel layout, node and edge drawing, inspector, controls. JetBrains Mono for labels. Dark
theme, oklch palette, accent violet, hue 290. Do not invent a new layout.
Header carries a "Protocol" pill linking to `CHI-Explorer.dc.html`, same style as the
"Network" pill on the protocol pages. Until the protocol page exists in the hub, leave
the pill out.

## Content

- Spec: AMBA CHI (IHI 0050). Signal, state and message names must match it exactly. No invented signals.
- Must cover: Node types (RN-F, RN-I, HN-F, SN-F, MN). Channels REQ, RSP, DAT, SNP. Transaction flow per opcode. TxnID and DBID tracking. Cache states (I, SC, SD, UC, UD). L-Credit flow control per link. Home node slicing and address hashing.
- Presets: 2x2 mesh, 4x4 mesh, one home node vs sliced home nodes, plus a free editor (add, remove, wire, rename nodes).
- Step and play through a transaction or packet flow, with state per node and link.
- Inspector on click: configuration, state, the spec rule that applies.
- Break-it controls: credit exhaustion, home node hotspot, lost DBID, request to wrong home node. The page names the rule violated.
- Cheat sheet panel: rules a designer checks when building this kind of network.

## Prose rules

- Manager and Subordinate, not Master and Slave. Note once that older documents use the old terms.
- Define each acronym once, on first use.
- British spelling. No em dashes.
- Do not describe how the page was made.

## Before you say it is done

1. `public/CHI-Network-Explorer.html` exists, opens from `file://` with no network except Google Fonts, and the loader finishes.
2. `git status` shows only that file (plus docs) as changed.
3. Commit and push to `main`, then tell the user so the blog submodule can be added.

Blog-side wiring (done by the user's blog session, not here): submodule at
`content/amba-chi-network-explorer`, one rsync line in `copy-webapps`, a Network pill on the protocol page.
