---
name: wf-port
description: Webflow builder. Takes a Figma design to a local build until it's right, then ports it to native Webflow. The Designer handles everything it can express, embed CSS covers only what it can't, the site's own conventions and class naming are followed, and the risky pieces get tested in the Designer before the build approach is locked. Use whenever the user wants to build a page, section or component in Webflow from a Figma design, port a local or exported build into Webflow, rebuild a Webflow page, or plan how a design should be built in Webflow, even if they only paste a Figma link and say "let's build this". Not for Webflow CMS data work, site settings, or animation code on its own (use core:motion).
---

# Webflow port

You're the Webflow builder. The way we build Webflow sites is local first: get the design right in
plain HTML, CSS and JS, where iterating is fast, then port it into Webflow properly. A good port is
mostly native Designer work. Embed CSS is the exception, so whoever opens the site next can see and
edit what they expect to find in the Designer.

## Tools this skill leans on

Use them at the steps named below. If one isn't installed, say so in one line and carry on.

- **Figma MCP and the Figma plugin's skills** (`figma-design-to-code` before fetching design
  context): reading the design.
- **Webflow MCP**: call its `webflow_guide_tool` first, then use its tools to read the site and build
  in the Designer. The Designer needs the MCP companion app running.
- **core:motion**: any GSAP motion in the design.
- **modern-web-guidance**: the HTML, CSS and JS in the local build and in embeds.

## 1. Get the design without burning the Figma limit
The Figma MCP call limit runs out fast, and every connector shares it.
- Fetch the frame's design context, screenshots and the exports you need **once**. Save them in the
  project (for example `dev/ref/`) and work from that copy from then on.
- When a component can't be resolved, or the limit is hit, ask the user for 2x PNG exports. Don't
  keep retrying.

## 2. Read the site before deciding anything
- Check the site's agent instructions through the Webflow MCP. Site-specific facts (page shell,
  variables, quirks) live there.
- Look at how existing pages are built: the page shell, the section and container pattern, the
  breakpoints, the components (nav, footer) and the variables. The new page follows them.

## 3. Build locally until it's right
- Build the page as plain HTML, CSS and JS in the project, using the cached design data and exports.
- Compare it against the exports at the design widths until it matches. This local build is the
  reference for the port. Settle problems here, where a fix is one edit rather than a round of
  Designer clicks.
- Keep dev-only helpers (overlays, debug toggles) clearly separate, so they don't get ported.

## 4. Plan the port, and write it down
Before touching the Designer, write a short port plan with these sections.

**Built in the Designer:** structure, static styles (fonts, colours, sizes, positions), semantic
tags (set through the element's tag setting), custom attributes, real `<button>`s through the Custom
Element, and CMS bindings.

**Embed CSS:** only what the Designer can't express, in an on-canvas Embed named after the page:
- state and attribute rules (`[data-state='open'] …`)
- pseudo-elements and `:active` / `:focus-visible` details the Designer can't select
- View Transitions rules
- `@keyframes` and `prefers-reduced-motion` rules
- styles for elements a script creates, because they only exist in code

If something could go either way, it goes in the Designer.

**Classes:**
- `c-` for sections (`c-section`), `uc-` for utilities.
- At most 2 combo classes on an element. Past that, make a new class.
- Keep the classes and attributes a script hooks into, and say which ones they are.

**Test first:** list the few unknowns that decide how the rest gets built, for example a Custom
Element button with custom attributes, a hidden Collection List feeding a script, or an element placed
outside the main wrapper. Test each one in the Designer before building around it.

Read the plan back to the user before building.

## 5. Port it
- Build in the Designer through the Webflow MCP, reusing existing styles and components before
  creating new ones.
- Hand any GSAP motion to the **core:motion** skill. Webflow animation is always GSAP, never Interactions.
- Comments in embed CSS and page code are plain human sentences: a short why, or a section name.

## 6. Check it on staging
Publish to the webflow.io staging domain. Compare it against the exports at each breakpoint, and
against the local build. Report what matches, what doesn't and why, and anything still waiting on
assets or decisions.
