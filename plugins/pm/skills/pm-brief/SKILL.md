---
name: pm-brief
description: Turn work that's already done or under way into a SHORT, plain-language brief a PM, client, or other non-technical stakeholder can read in minutes and act on. Use whenever the user asks to "write this up for the PM", "make a client update", "summarize this for stakeholders", "explain this to a non-technical person", "PM brief", "status update", "progress report", "handoff note", or wants questions/decisions put to a PM or client. Only when the result is a document someone else will read; a quick write-up for the user themself stays in chat. Runs mostly on its own with at most one round of questions. Strips jargon, turns open questions into clear decisions, and checks the draft with a reviewer who has never seen the project. NOT for long-form documents written collaboratively from scratch (specs, PRDs, RFCs, design docs, proposals): use doc-coauthoring for those if it's available.
---

# PM Brief

The working session is full of internal vocabulary (code names, ticket IDs, architecture terms) and it can no longer tell which words are jargon. This skill gets around that: pull out the facts, rewrite them for the reader, then have a reviewer **with no project context** read the draft cold and flag anything unclear.

Follow the steps in order. Don't skip step 4: it does most of the work.

## 1. Pin down the audience (one round, at most)

You need the **reader** (`pm`, who knows the product but not the code, or `client`, who knows only what they're paying for; default `pm`), the **purpose** and **decisions** the reader has to make, the **deadline** if any, and the **topic**. Infer what the conversation already makes clear and ask about the rest in **one** message. If only minor details are missing, assume sensible defaults and say what you assumed.

## 2. Pull out the raw facts (internal; don't show this as the deliverable)

Make a plain list. Jargon is fine here:
- What changed or was built, and why it matters to users, the business or the schedule
- What's done, in progress or blocked
- Decisions: which are still **open** (with the real options, costs and your recommendation) and which are **already made**
- Risks, open unknowns, timeline

Take facts from the conversation first, then recent `git log` / `git diff` and any open PR. Ask rather than guess.

## 3. Write the draft for the reader

1. Load the project glossary (see **Glossary** below) and use its plain-language versions.
2. **Read [style.md](style.md) before writing a word.** It sets the voice, rhythm, formatting and hierarchy, and lists phrases to avoid. It applies to every output (markdown, doc or page).
3. **Read an example and match its rhythm:** use `<project root>/.claude/pm-brief-example.md` if it exists (a real brief the team liked); otherwise [example.md](example.md). The example's facts are fictional: never copy its content.
4. Use the layout in [template.md](template.md), but **only the sections that carry something the reader needs.** "In short" is always there. Risks, status and the appendix go in only when they're real and the reader would act on them. Make it as short as the content allows: often half a page, sometimes one paragraph. A brief that needed "way shorter" was a failed brief.
5. Writing rules:
   - Describe **what users and the business experience**, not how it's built. ("Users stay logged in on both devices", not "refactored the session token store".)
   - Keep sentences under ~20 words. No acronyms unless the reader uses them daily (ok: "app", "beta", "login"; not ok: "SSR", "RLS", "CI", "migration").
   - No internal names: no repo, service, branch or function names, and no ticket IDs in the body. If something truly needs naming, describe it ("the payments system").
   - Write every **open** question as a **decision** in the format the template gives: a plain title, 2–3 options each with a cost, a recommendation, and a default if there's no answer by the deadline. Never ask an open "how should we handle X?" question.
   - A decision **already made** is stated as made, in one line ("We're going with the single-command fix"). Don't lay out options for it.
   - No backstory the reader doesn't need to act: how the issue was found, earlier discussions, who raised what and when.
   - Put any technical detail that has to stay in the **Appendix**, and only what the reader actually needs there (for example, the exact command someone outside the team has to run).
6. **If the reader is `client`**, also remove: internal team names and people, ticket and PR IDs, blame ("the backend team broke…"), the internal process (how the work was done or argued over), unconfirmed dates, and anything about other clients. Use a confident, neutral tone and state what is delivered and what's next.
7. **Run the style lint** on the markdown draft (save it to a temporary file first if needed). The script is `scripts/lint_brief.py` in this skill's own folder:

   ```bash
   python3 <this skill's folder>/scripts/lint_brief.py <draft.md>
   ```

   The lint is advisory: fix what it flags unless there's a clear reason not to (for example a quoted product name). It skips the Appendix. If `python3` or the script isn't available, check the draft against style.md by hand.

## 4. Cold-reader review (required)

The reviewer must **not** see this conversation, or it will share your blind spots.

**First, write the fact check.** From the step 2 facts, write 3–5 questions a reader of this brief must be able to answer, each with the correct answer (keep the answers to yourself). Cover, where they apply:
- for each open decision: the options, what each costs, and whether it moves any other date
- what happens if the reader doesn't reply, and by when
- the most important date (launch, delivery, next milestone)
- what changes for users, and whether anyone is affected right now
- whether the reader has to do anything at all

Phrase the questions the way the reader would ask them ("When does the coach portal launch?", "What does option B cost us?"), without using the brief's wording as a hint.

- **If you have a subagent / Agent tool:** start a **fresh** general-purpose agent. Do **not** fork the session or give it conversation history. Its prompt is the text of [cold-reader-prompt.md](cold-reader-prompt.md), with `{{READER}}` filled in (`pm` or `client`), the full draft pasted where `{{DRAFT}}` is, and the numbered questions (**without** answers) where `{{QUESTIONS}}` is. Pass nothing else: no project background, no glossary, no hints about what the doc "should" say.
- **If there's no subagent tool:** do the review yourself, strictly following the same prompt. Read the draft as if for the first time, pretend you know nothing about the project, and be harsh. Tell the user the review was a self-check, which is weaker than a cold reader.

Then:
1. Compare the reviewer's **"What I think I'm being asked to decide"** with the real open decisions from step 2. If they don't match, the draft failed, whatever else the reviewer said.
2. Check the reviewer's **fact check** answers against your answers. Every wrong, partial, guessed or "the document doesn't say" answer means the brief has a gap: fix the **brief**, never the question.
3. Fix every flagged term and sentence, and rewrite every line flagged in section 6 (sounds generated or corporate) following style.md. For each flagged term, add an entry to the glossary (see below).
4. **Run a second round only if the first one failed** (the decisions didn't match, or the fact check found a gap). Use a **new** fresh agent on the revised draft and the same questions. Otherwise stop after one round.
5. **Never more than 2 rounds.** If anything is still flagged, list it for the user under "Reviewer still flagged" and let them decide.

## 5. Deliver

If the user named a destination (a Google Doc, a page, a file), use it. Otherwise choose the first option the environment supports:
1. **Doc:** if a first-party document connector or doc tool is available, create a doc there. If a `docs` skill is listed in this session, load it before the first docs call and follow it. Keep the hierarchy from style.md: one title, the template's sections as headings, bold only where style.md allows.
2. **Page:** otherwise, if an Artifact / page-publishing tool is available, publish it as a private HTML page. Before writing the page, load the `artifact-design` skill if it's listed, then follow [visual.md](visual.md) for the look: a calm memo, not a dashboard.
3. **File:** otherwise, write it to `docs/pm-briefs/YYYY-MM-DD-<short-topic>.md` in the project (create the folder if needed) and give the path. The markdown hierarchy from style.md is the formatting.

**Read it back from the destination before handing it over.** Connectors don't always render markdown: check that the headings, bold, lists and tables came out as formatting, not as raw symbols or flat text, and fix it there.

Then tell the user, briefly:
- where the brief is (link or path)
- the decisions it asks for
- which glossary terms you added
- anything the reviewer still flagged, or any assumption you made in step 1

Don't paste the whole brief into chat unless the user asks; they asked for something to share.

## Glossary

Each project has its own glossary; this skill is shared across all of them.

- **Location:** `<project root>/.claude/pm-glossary.md` (the project root is the git root, or the working directory if there's no git).
- **If it's missing**, create it on first use with this header:

  ```markdown
  # PM Glossary
  Internal term → how to say it to a PM or client. Used by the pm-brief skill; edit freely.

  | Internal term | Plain language | Notes |
  |---|---|---|
  ```

- **Add an entry** whenever the cold reader flags a term, or when you replaced a jargon term yourself while writing. One row per term. Don't add duplicates; improve an existing row instead.
- Treat the user's edits as final: if they changed a row, keep their wording.
- Mention new entries in your final summary so the user can correct them.
