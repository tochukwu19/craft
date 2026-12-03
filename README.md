# craft

The team's Claude Code skills. Each one is a specialist you call for one job, and it carries the
calls we've learned the hard way: the bugs that cost us days, the shortcuts that came back, the checks
that kept paying off.

It isn't a dump of everything we know. A thing gets in only when it clears the bar below.

## The skills

| Call it as | Specialist | Call it when | Status |
|---|---|---|---|
| `/core:sanity-check` | Plan reviewer | You have a plan, approach or fix and want it taken apart before any code | Judged |
| `/core:motion` | Motion engineer | You're writing or reviewing GSAP, ScrollTrigger or Lenis code | Judged |
| `/webflow:wf-port` | Webflow builder | You're building a Webflow page from a Figma design, or porting a local build into Webflow | Built from judged items; step order new |
| `/pm:pm-brief` | Translator | A PM or client needs a short, plain-language update with clear decisions | Judged |

Plugin skills are named `plugin:skill`. They also load on their own when a request matches their
description, so you rarely need to type the name.

They follow the order work happens: sanity-check → build (wf-port, motion) → pm-brief.

What each one believes, and what using it looks like: [docs/skills.md](docs/skills.md).

Setup by role, walkthroughs and how to propose a lesson: the
[playbook on Notion](https://www.notion.so/42b222e3feff8139a5b3c5248a73c019).

## Install

In Claude Code:

```text
/plugin marketplace add tochukwu19/craft
/plugin install core@craft
/plugin install webflow@craft
/plugin install pm@craft
```

Working on the repo itself? Point the first line at your local checkout instead.

Then copy the working agreement into your `~/.claude/CLAUDE.md`: [docs/working-agreement.md](docs/working-agreement.md).
It holds the rules that apply in every session (comments, review before commit, commit messages,
which tool to reach for), which skills can't carry because they only load when a task calls for them.

### The toolkit

What we work with. Set these up alongside the pack. Skills that hand work to a tool say so, and
carry on if it's missing.

| Tool | What it's for in our work | Skills that call it |
|---|---|---|
| Built-in browser (Claude desktop app) | Previewing dev servers, reading pages, quick click-through checks | — |
| Chrome DevTools MCP and its skills | Depth: performance traces, LCP and Core Web Vitals, Lighthouse, accessibility, memory, cookie and 401/403 debugging, network and console | motion |
| Claude in Chrome | Only when a task needs your real Chrome profile and sign-ins | — |
| modern-web-guidance | Before writing any HTML, CSS or client-side JS | sanity-check, motion, wf-port |
| GSAP official skills (`/plugin marketplace add greensock/gsap-skills`) | GSAP API usage | motion |
| Shopify AI Toolkit | Any Shopify theme or API work | sanity-check |
| Webflow MCP | Reading a site and its agent instructions, building in the Designer | wf-port, sanity-check |
| Figma MCP and the Figma plugin's skills | Reading designs | wf-port |

Which tool to reach for when is in the working agreement, so it applies in every session.

## The bar

An item goes into a skill only if all four hold:

1. **It cost us something:** it burned us more than once, or badly once.
2. **Claude gets it wrong without being told:** if a plain session (Claude Code with no skill
   loaded) already does it right, writing it down adds nothing. "One animation owner per element"
   passes: left alone, Claude adds a second tween or patches the clash with `overwrite: "auto"`.
   "Reproduce the bug before fixing it" fails: a plain session already does that, which is why the
   debugging skill was cut.
3. **It holds beyond one client:** no site IDs, no one-off facts.
4. **You can tell whether it was followed:** "be careful" doesn't count; "each element has one
   animation owner" does.

Defined and battle-tested only. Tools we're still building stay out until they're settled.

Things that were judged but have no skill to live in yet, plus what's parked:
[docs/candidates.md](docs/candidates.md).

## Segments

Skills are grouped into plugins by where they apply:

- **core**: holds on any project. If an item fits two segments, it goes here.
- **webflow**: building on Webflow.
- **pm**: work written for PMs and clients.
- **product** (including Shopify themes): no skills yet. It gets a plugin when its first skill
  clears the bar.

## Adding or changing a skill

1. Start from a real case: what went wrong, on which kind of project, and what fixed it.
2. Check it against the bar, and against what the tools in the toolkit already cover.
3. Put the rule inside the specialist that would use it, with a line of why. Don't make it a
   standalone rule.
4. Add or update the skill's section in [docs/skills.md](docs/skills.md), with a real example.
5. Bump the plugin's `version` in its `.claude-plugin/plugin.json`.

### Writing the change

Every line in a skill is read each time it runs, so each one has to earn its place. Stop at the first
step that handles the change:

1. **Fix the tool first.** If a clearer error message, a flag or a script would prevent the mistake,
   do that instead of adding an instruction.
2. **Add nothing a fresh session already does.** If Claude gets it right without being told, leave
   it out.
3. **Edit the line that already covers the idea** instead of adding a new one next to it.
4. **Put it at the lowest level that reaches Claude in time:** the description (decides when the
   skill loads), then the skill file, then a reference file it reads only when needed.
5. **Rule in the skill, story elsewhere.** The skill gets the rule and one line of why. The full
   story goes in the commit message or the skill's section in [docs/skills.md](docs/skills.md).

When you're unsure a skill helps, test it: run the same task with and without it, and keep only
what makes a difference.

Adapted from gstack's [`/write-skill`](https://github.com/garrytan/gstack/blob/main/docs/skills.md#write-skill)
and its "Earn Its Place" principle ([ETHOS.md](https://github.com/garrytan/gstack/blob/main/ETHOS.md)).
