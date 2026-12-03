# Candidates and parked items

Things that were judged but don't have a skill to live in yet, or were parked. Nothing here is
loaded by Claude. An item moves into a skill when a skill that would use it exists and the item still
clears the bar.

## Kept, waiting for a skill

- **Performance: measure the floor first.** Before setting a speed target, measure the bare page (HTML
  plus the platform's own CSS and nothing else). That's the best the page can do on this platform. On
  one site the floor was 3.0–3.5s LCP, so a 2.5s target was never reachable. Use the same method
  before and after (same tool, version, emulation and throttling), at least 5 runs, and compare
  medians and breakdowns, not one headline number.

## Parked
- **A debugging specialist** (`investigate`): built and removed. Its steps (confirm what's running,
  reproduce, prove the cause, fix at the source, test every path) are things Claude already does. A
  debugger comes back only if it's built from cases where a plain session actually went wrong.
  gstack reached the same conclusion independently: it cut its own `/investigate` after a test on 18
  real bugs showed no meaningful gain (+2.8 points, within noise) at about 43% more cost per fix
  ([gstack docs](https://github.com/garrytan/gstack/blob/main/docs/skills.md#investigate-cut)).
- **CSS before GSAP** (scroll-driven animations, View Transitions): stays parked until it has replaced
  a GSAP scroll animation on a real project.
- **Product:** nothing has cleared the bar yet. Shopify theme work belongs here when something does.
- **Proof-of-concept lessons** (demo clocks, relative seed dates, business rules in the server): this is
  regular work, but these lessons are left out for now.
