# Confluence Publishing Protocol

Use this reference only when the user explicitly asks to create, update, publish, attach images to, or sync a Confluence page. Do not publish by default; normal output is a copyable Confluence Wiki Markup artifact.

## Preconditions

- Confirm target Confluence space, parent page, page title, and whether to create a new page or update an existing page.
- Discover available Atlassian/Confluence MCP servers, browser sessions, CLI tools, or API credentials in the current platform.
- If no publishing capability is available, return the final Wiki Markup and state what access/export is needed.
- Never overwrite an existing page without checking the current page title/version or asking for explicit confirmation.

## Publishing Workflow

1. Validate the generated Wiki Markup with `scripts/validate_confluence_spec.py` when local commands are available.
2. Search for an existing page by exact title in the target space when updating.
3. If updating, read the current page body/version first and preserve unrelated content unless the user asks to replace the whole page.
4. Upload or attach referenced images only when required by the document and supported by the connector.
5. Publish the page, then return the page URL, title, space, and whether it was created or updated.
6. If publishing fails, preserve the generated artifact and report the exact blocker.

## Attachment Rules

- Use stable, descriptive filenames for screenshots and exports.
- Attach images before referencing them in page body when the API requires attachment IDs or URLs.
- Do not embed local filesystem paths in published pages.
- If an image is derived from Figma or a screenshot, include it in `来源与依据` or a short source note.

## Safety Rules

- Publishing is an explicit side effect. It requires an explicit user request.
- Do not delete pages, attachments, or comments unless the user explicitly asks.
- Do not expose API tokens, cookies, or private URLs in the final answer.
