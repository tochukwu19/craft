# Working agreement

These rules apply in every session, so they can't live in skills: a skill only loads when a task
calls for it. Copy the block below into your `~/.claude/CLAUDE.md` (or a project's `CLAUDE.md`).

```markdown
## How we work

- **Comments:** in product code, one line of why, and only where the code can't say it. In code that
  goes into Webflow, plain human sentences: a short why or a section name. No essays, no process
  notes ("approved on…", "pending").
- **Review before commit:** finish and verify the work, say what's ready and what was checked, and
  commit only after I've reviewed it.
- **Commit messages:** follow the repo's convention. If it has none, one line, two at most, in plain
  words. No co-author or Claude attribution lines.

## Tools

- **Browsers:** the built-in browser for previewing dev servers, reading pages and quick
  click-through checks. Chrome DevTools MCP when the task needs depth: performance traces, LCP and
  Core Web Vitals, Lighthouse, accessibility, memory, cookie and 401/403 debugging, or detailed
  network and console work. Claude in Chrome only when the task needs my real Chrome profile and
  sign-ins, or I ask for it.
- **Frontend:** consult modern-web-guidance before writing HTML, CSS or client-side JS, and check
  the change in a browser afterwards using the browser rule above.
- **Shopify:** use the Shopify AI Toolkit for any Shopify theme or API work.
```
