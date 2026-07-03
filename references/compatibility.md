# Compatibility

Use this reference only when the user asks whether the skill can run across Claude, Codex, opencode, Hermes, or other agents, or asks how to install or port it.

## Portable Core

The portable skill contents are:

- `SKILL.md`: the main instructions and routing rules.
- `references/`: optional context loaded only when relevant.
- `scripts/`: deterministic helpers and validators. Agents without local execution can still follow the documented behavior manually.
- `examples/`: golden examples for output shape and quality.

Do not hardcode Codex-only tools into the general workflow. Prefer capability descriptions such as "use the available browser/OCR/vision/MCP/Figma connector" and let the runtime choose the concrete tool.

## Suggested Locations

| Agent/runtime | Suggested location or usage |
| --- | --- |
| Codex | `~/.codex/skills/confluence-requirements-spec` |
| Claude / Claude Code | `~/.claude/skills/confluence-requirements-spec` when the environment supports local skills. |
| Generic Agent Skills runtime | Place the folder in the configured skills directory. |
| opencode, Hermes, or unknown runtimes | If auto-discovery is not supported, provide `SKILL.md` as instruction context and keep `references/`, `scripts/`, and `examples/` accessible by path or attachment. |

## Tool Adapter Expectations

When the skill needs external extraction, the agent should discover available adapters at runtime:

- Confluence: use MCP, REST API, browser automation, or manual Wiki Markup output depending on access.
- Figma: use MCP, Figma API, browser export, screenshot capture, or URL parsing helper.
- Documents: use available document/PDF/spreadsheet/presentation tools or OCR/vision fallback.
- Images/screenshots: use vision/OCR tools before drafting.
- Web links: browse or request provided content when access is unavailable.

If a runtime lacks an adapter, the agent should state the limitation and produce the best possible document from available source material instead of inventing missing evidence.

## Portability Checks

- Keep frontmatter fields simple: `name` and `description`.
- Keep instructions platform-neutral in `SKILL.md`.
- Keep examples plain text and Confluence Wiki Markup, not app-specific UI output.
- Keep validators optional: useful when local execution is available, not required for runtimes that cannot execute scripts.
