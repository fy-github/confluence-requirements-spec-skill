# Input Acquisition Protocol

Use this reference before drafting when requirements come from files, screenshots, images, Figma links, web pages, exported designs, or mixed source materials.

## Source Inventory

First list every source and classify it:

| Source type | Examples | Extraction goal |
| --- | --- | --- |
| Text | chat message, pasted notes, Markdown, plain text | Extract explicit business rules and unresolved questions. |
| Document | `.docx`, Google Docs export, RTF, TXT | Extract headings, comments, tracked changes, tables, and embedded images. |
| PDF | text PDF, scanned PDF, annotated PDF | Extract text; render pages or OCR when visual layout matters. |
| Slides | `.pptx`, Keynote export, Google Slides export | Extract slide text, notes, diagrams, UI flows, and annotations. |
| Spreadsheet | `.xlsx`, `.csv`, `.tsv`, Google Sheets export | Extract tables, status matrices, rule tables, formulas, and data dictionaries. |
| Image | PNG, JPG, screenshot, whiteboard photo | Extract visible text, UI layout, states, flows, annotations, and uncertain OCR text. |
| Figma | Figma file, page, frame, prototype, comment link | Extract exact frame/page context, visible UI text, component states, annotations, flow links, and relevant screenshots. |
| Web link | Confluence, product docs, tickets, prototypes | Extract visible text, screenshots when needed, and linked context. |

## Tool and Skill Routing

Use the best available capability for each source. Prefer structured sources over screenshots when both exist. Discover the current platform's available MCP servers, plugins, connectors, browser tools, vision tools, and skills before choosing a route; do not hardcode a Codex-only tool name when running under Claude, opencode, Hermes, or another agent.

| Input | Preferred route | Fallback route |
| --- | --- | --- |
| DOCX / Word / Google Docs export | `documents` skill or document parser | Convert/export to text plus inspect embedded images manually. |
| PDF | `pdf` skill, text extraction, page rendering | OCR rendered pages if scanned or layout-heavy. |
| PPTX / Slides | `presentations` skill | Export slides to images and use vision/OCR. |
| XLSX / CSV / TSV | `spreadsheets` skill | Parse as tables and summarize formulas/rule matrices. |
| Image / screenshot | vision/image understanding, OCR | Ask for a higher-resolution image if text or controls are unreadable. |
| Figma link | Figma MCP/design connector if available | Browser access with logged-in session; if unavailable, ask for exported frames or screenshots. |
| Web link | Browser/MCP connector | Ask user for exported content or screenshots when access is blocked. |

Use MCP tools when the platform exposes them. If no MCP is available, use any equivalent platform connector, browser, file parser, OCR, or vision capability. If none can access the source, do not guess; ask the user for an export or screenshot.

## Figma Precision Rules

When a Figma link is present:

1. Resolve the link target as precisely as possible: file, page, frame, section, node, prototype screen, or comment.
2. When local Python is available, run `scripts/parse_figma_url.py <url>` first to identify `kind`, `file_key`, `node_id`, `page_id`, `comment_id`, and `mode`.
3. Prefer Figma MCP or a design connector that can read nodes, layer names, component variants, text layers, comments, and prototype connections.
4. If using a browser, open the link, confirm access, identify the current page/frame, and capture relevant screenshots at readable zoom.
5. Extract visible UI copy exactly when legible. Preserve button labels, tab names, form labels, empty states, error messages, and status text.
6. Identify interaction intent from prototype links, annotations, comments, or visible flow arrows. Do not invent interactions from a static frame.
7. If multiple frames represent states, map them as state changes rather than separate unrelated screens.
8. If the link cannot be accessed, ask for exported PNG/PDF frames and any related comments or prototype notes.

## Image and Screenshot Rules

- Separate observed UI facts from inferred behavior.
- Record unreadable text as uncertain instead of silently normalizing it.
- Treat visual hierarchy, disabled states, selected states, warnings, and empty states as potential requirements.
- If a screenshot conflicts with written text, include the conflict in `待确认问题`.
- For low-resolution sources, ask for a clearer export before making behavior-specific claims.

## Source Synthesis Rules

- Merge sources into one rule set; do not create one requirement document per source unless the user asks.
- Prefer the most explicit source when conflict exists: direct user correction > written requirement > structured design annotations/comments > visible UI > inferred behavior.
- Add `来源与依据` to the final Confluence document whenever any source beyond the user's current plain-text instruction informs the output.
- Add a source-derived assumptions section only when assumptions materially affect implementation.
- Include acceptance criteria for UI states, permissions, errors, empty states, loading states, and search/filter behavior visible in the sources.
- Do not include confidential source excerpts beyond what is needed for the requirement document.
