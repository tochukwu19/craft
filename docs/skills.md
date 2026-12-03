# Skill deep dives

What each skill is for, what it believes, and what using it looks like. The skills themselves live
in `plugins/<plugin>/skills/<name>/SKILL.md`. This page is for people.

| Skill | Specialist | What it does |
|---|---|---|
| [`/core:sanity-check`](#sanity-check) | **Plan reviewer** | Takes a plan apart before any code, and ends with go / go with changes / rethink. |
| [`/webflow:wf-port`](#wf-port) | **Webflow builder** | Figma design → local build until it's right → native Webflow. |
| [`/core:motion`](#motion) | **Motion engineer** | Writes or reviews GSAP motion against the checks that have actually cost us time. |
| [`/pm:pm-brief`](#pm-brief) | **Translator** | Turns work into a short brief a PM or client can act on. |

They run in the order work happens: **sanity-check** before building, **wf-port** and **motion** while
building, and **pm-brief** when someone outside the code needs to know. Below, skills go by their short names.

---

## sanity-check

This is the **plan reviewer**.

"Sanity check the plan" comes up again and again across our projects, because it keeps paying off.
One plan needed three rounds of checks, and each round found new problems. A hand-measured offset
shipped because nobody asked whether it was the structural fix. A print layout reshaped the live page
because that made it easier to test.

### What it believes

- **Understand the ask before judging the plan.** Split it into parts, name what each really costs,
  and say when a smaller version is the right answer.
- **Current over remembered.** It checks the approach with modern-web-guidance, the Shopify AI Toolkit,
  a Webflow site's own agent instructions, or motion, depending on what the plan touches.
- **Structural over shortcut.** It flags numbers derived from other elements' sizes, workarounds where
  the platform has a native way, and mechanisms heavier than the result needs.
- **The product isn't bent for testing.** Code added to make something easier to check must never
  change what users get.

### What you get

A verdict, **go**, **go with changes** or **rethink**, with the reasons behind it.

---

## wf-port

This is the **Webflow builder**.

We build Webflow pages local first: get the design right in plain HTML, CSS and JS, where a fix is
one edit, then port it into Webflow properly. On one client's home page, the local build matched
Figma to about a pixel before the port started. About a third of its CSS ended up as embed CSS, the
parts the Designer can't express. The rest became normal Designer styles that the next person can
find and edit.

### What it believes

- **Ration Figma.** The MCP call limit runs out fast. Fetch once, cache it, work from exports.
- **Read the site first.** Its agent instructions and existing pages decide the shell, breakpoints
  and components the new page follows.
- **Local until it's right.** The local build is the reference the port is checked against.
- **Designer first.** Embed CSS only for what the Designer can't express: state rules, pseudo-elements,
  View Transitions, keyframes, reduced motion, script-created elements.
- **Our class naming.** `c-` for sections, `uc-` for utilities, at most 2 combo classes, then a new class.
- **Test the unknowns first.** The few pieces that decide the build approach get tried in the Designer
  before anything is built around them.
- **Motion goes to the motion skill,** and Webflow animation is always GSAP.

---

## motion

This is the **motion engineer**.

GSAP rarely breaks because someone used the API wrong, and GSAP's own skills cover the API well.
Our motion bugs have been structural:

- **Two writers on one element.** A GSAP tween and scroll code both moved a hero title. GSAP took
  over the CSS `translate` and reset it, so the title got stuck about 500px down whenever the page
  looped mid-switch.
- **More mechanism than the effect needed.** Lenis's built-in infinite scroll with a backward clamp
  failed intermittently. Normal bounded scroll plus a manual forward wrap fixed it in a few lines.
- **Animation holding the page hostage.** A hero poster created by JavaScript couldn't paint until the
  bundle ran, and LCP sat at 12.8s. Putting the image in the HTML brought it to about 3.9s.

motion exists to catch those before they ship.

### What it believes

- **One source of truth per element.** Two tweens or triggers translating the same element are two
  sources of truth. Give the motion one owner: one timeline or one ScrollTrigger, and remove the
  duplicate. The same goes for Webflow sticky vs a GSAP pin, `scroll-snap` vs a GSAP slide, and CSS
  transforms vs GSAP.
- **Weigh the complexity.** Not "pick the simplest", but every moving part has to earn its place,
  because someone else will read this code in Webflow or in the repo. Before writing, it says which
  mechanism it chose and why.
- **First paint belongs to the HTML.** The key visual paints without JavaScript; JS only animates it.
  If the script is off, slow or fails, the page still shows a sensible state and nothing stays hidden.
- **Clean up what GSAP didn't create.** `matchMedia` reverts GSAP's own work. The cleanup removes
  the listeners, observers and classes your code added.
- **Lenis runs on GSAP's clock**, with one instance that every script can reach.
- **Webflow animation is always GSAP**, never Interactions, with one pinned copy loaded site-wide.

### Two modes

**Write**: finds everything already moving the element, weighs the approach out loud, writes to the
checks, then verifies in a real browser across a breakpoint switch, a resize and reduced motion,
with a DevTools trace for smoothness.

**Review**: reports findings by severity (Critical / High / Low), each with `file:line` and a
concrete fix, plus questions for anything that looks intentional, and a short "what's solid". It
doesn't change code until you pick what to fix.

### What it hands off

| For | It uses |
|---|---|
| GSAP API usage | GSAP's official skills (`/plugin marketplace add greensock/gsap-skills`) |
| "Could the platform do this natively?" and browser support | modern-web-guidance |
| Jank and long tasks | Chrome DevTools MCP performance trace |
| One project's own conventions | that project's `animation-review` skill, only where it exists |

### Example

This is a real bug. The review below is written the way motion would report it.

One client's home page has two modes. Its hero title has two jobs: a GSAP tween animates it when the
mode switches, and scroll code raises it with CSS `translate` as you scroll. Whenever the page looped
back to the top in the middle of a switch, the title got stuck about 500px down.

> **You:** review the hero title, it sometimes gets stuck low after the loop.
>
> **motion:**
> **High:** two writers on `.home-hero_title`. The mode-switch tween animates the element's
> transform, and the scroll rise sets CSS `translate` on the same element. GSAP takes over any CSS
> `translate` it finds and resets it to `none`, so a switch that runs mid-loop wipes the rise.
> → Move the scroll rise to an inner `.home-hero_glyph` span and leave the title to GSAP. One writer
> per layer.

The inner span fixed it, and "one element, one animation owner" became the rule motion checks first.

---

## pm-brief

This is the **translator**. A working session is full of code names and ticket IDs, and it can no
longer tell which words are jargon. pm-brief:
- pulls out the facts and rewrites them for a PM or client
- turns open questions into decisions, each with options and a recommendation
- has a reviewer with no project context read the draft cold

### What it believes

- **Short wins.** Only the sections the reader needs. On one project the first brief carried every
  section; the one that went out was a paragraph and the command the client's admin had to run.
- **Decisions, not questions.** Open decisions get options, costs, a recommendation and a default.
  A decision already made is one line, with no options.
- **No backstory.** How the issue was found, or who raised what in June, doesn't help the reader act.
- **A cold reader catches what we can't.** A fresh agent with no project context reads the draft and
  answers a fact check. On another project it caught finance jargon the session had stopped noticing.
  A second round runs only if the first one failed.
- **Check it where it lands.** A Google Doc once went out with broken formatting. The brief is read
  back from its destination before the link is handed over.
- **It's for documents.** A quick write-up for you stays in chat.

See `plugins/pm/skills/pm-brief/` for the style guide, template and example.
