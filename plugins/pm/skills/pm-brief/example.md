<!--
EXAMPLE ONLY. The project, facts, names and numbers below are fictional.
Copy the shape, rhythm and level of detail. Never copy the facts into a real brief.
A project can override this with its own <project root>/.claude/pm-brief-example.md.
-->

# Live stats are faster; coach portal slips a week

**For:** PM · **Date:** 2026-11-21 · **Decisions needed by:** Thu 27 Nov

## In short

Game stats now update live, within about 5 seconds, instead of every 15 minutes. The coach portal is about a week late because the work that controls who sees which team's data isn't finished. We need two decisions from you by **Thursday 27 Nov**.

## What changes for users

Fans watching a game see scores and player stats move almost as it happens. Before, the numbers jumped every 15 minutes, which looked broken during close games.

Nothing changes for coaches yet. Their portal (where coaches will review their own team's stats) stays hidden until that permissions work is done.

## Decisions needed

### 1. Should we load past seasons, or start from this season?

- **Option A: This season only.** Coaches see stats from the current 2026–27 season onward. *Cost:* nothing extra, ready now.
- **Option B: Load the last five seasons.** Old stats from 2021–22 onward show up in the portal, so coaches can compare players over time. *Cost:* about 3 days of work, roughly **$400** one-off on our hosting bill, and the portal launch moves from 5 Dec to about 10 Dec.

**We recommend:** A for launch, and load past seasons in January if coaches ask for it.
**If we don't hear back by Thu 27 Nov:** we'll go with A.

### 2. What happens when someone is logged in on two devices?

This is happening to fans in the live app today: if someone is logged in on a phone and a laptop, one of them sometimes gets logged out at random. It's annoying, not a security risk.

- **Option A: Newest device wins.** Logging in somewhere new logs the old device out, with a clear message. *Cost:* 1 day.
- **Option B: Stay logged in everywhere.** *Cost:* 3 days, done by a different engineer, so the portal date doesn't move.

**We recommend:** B. Coaches will switch between laptop and tablet on game day, and being kicked out mid-game is the complaint we'd hear most.
**If we don't hear back by Thu 27 Nov:** we'll go with B.

## Status

| Item | Status | Notes |
|---|---|---|
| Live game stats | Done | Live for all users since Tuesday |
| Coach portal permissions | In progress | Controls who can see which team's data |
| Coach portal launch | Blocked | Waiting on permissions; now likely Fri 5 Dec |
| Two-device logins | Not started | Waiting on decision 2 |

## Risks and timeline

- If the permissions work hits a snag, the coach portal could slip past 5 Dec. We'll know by Wed 26 Nov and tell you either way.
- Live stats depend on our stats provider (an outside company we pay for game data) staying up. We had one 10-minute outage this week; it recovered on its own.

## Appendix: technical details

Moved player-stats ingestion from the legacy cron to the SSE pipeline. RLS policies on `games` are WIP and gate the coach-portal feature flag. Multi-device issue is a race on token refresh. Backfill estimate: ~3 days of compute on Supabase.
