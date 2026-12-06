# CHI Network Explorer: build instructions for Claude

Interactive single-page explorer for networks of AMBA CHI components: mesh of request nodes, home nodes, subordinate nodes, crossbar points and the snoop network.
Part of the AMBA explorer family. The blog at lizard-spock.co.uk serves it from the
AMBA Explorer folder, so the file name is a contract.

## Source of truth and bundle

Standard layout for every AMBA network explorer repo (the blog imports them as submodules):

| Path | Role | Committed |
|---|---|---|
| `CLAUDE.md` | these rules | yes |
| `public/ProtocolExplorer.dc.html` | the only editable source | yes |
| `public/ProtocolExplorer.html` | compiled standalone bundle, about 2 MB | yes |
| `public/support.js`, `ds-base.js`, `_ds/` | design runtime and AMBA design kit | no (git-ignored) |

Never edit `public/ProtocolExplorer.html`. The blog copies it into the AMBA Explorer
site as `CHI-Network-Explorer.html`, so the file name here must stay `ProtocolExplorer.html`.
Do not rename it to `index.html`.

### Rebuild after every visible change

In Claude artifacts or Claude Design:

    super_inline_html:
      input_path:  public/ProtocolExplorer.dc.html
      output_path: public/ProtocolExplorer.html

In Claude Code (no `super_inline_html`): use the local fallback, which rewrites the SVG
attributes (`viewBox`, `refX`, `refY`, `markerWidth`, `markerHeight` to `sc-camel-*`)
and points the runtime tags at embedded assets. It seeds the runtime, design kit and
fonts from a finished sibling bundle:

```bash
SEED=~/code/web/morganp.github.io/content/amba-ahb-network-explorer/public/AHB-Network-Explorer.html
python3 tools/bundle.py unpack $SEED /tmp/seed-chi
python3 tools/bundle.py from-dc public/ProtocolExplorer.dc.html /tmp/seed-chi public/ProtocolExplorer.html
```

The fallback does not add the splash thumbnail that `super_inline_html` adds. Prefer
`super_inline_html` when it is available.

Check before finishing: serve `public/` (`python3 -m http.server --bind 127.0.0.1
--directory public`), open the bundle, click through every level and view, and confirm
the console has no errors beyond a storage-access warning.

Keep `<title>CHI Network Explorer</title>` in both the document head and `<helmet>`.
Without the head title the bundle splash reads "Bundled Page".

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

1. `public/ProtocolExplorer.html` is rebuilt from `public/ProtocolExplorer.dc.html`.
2. Commit and push to `main` (not a side branch), then tell the user so the blog submodule can be updated.

Blog-side wiring (done in the blog repo, not here): submodule at
`content/amba-chi-network-explorer`, one rsync line in `copy-webapps`, a Network pill on the protocol page.
