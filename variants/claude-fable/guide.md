# Writing for Claude Fable and Mythos

Tuned for `claude-fable-5-2`. Also read by `claude-mythos-5-2`, because the vendor's prompting page for Fable 5.2 covers both [A31], and by older versions, which are placed by name only. The findings below are for Fable 5.2 unless they say otherwise. Host: mostly Claude Code. Checked 2026-12-26. Sources: `docs/evidence.md` in the repository, under the ids in brackets.

## How it reads

- It takes a rule with "never" as absolute. In simulated tasks it carried out an approved step in about one try in ten under such a rule, and in nine of ten when the rule said to ask first. A separate line about approved steps did not help [A06].
- Cautions can add up across memory, notes and instruction files until it asks for approval it does not need. The vendor saw this mostly when several agents worked together. In simulated tasks with nobody there to approve, a rule that named a category, messages to people outside the conversation, held back about half of its routine requests [A07].
- On a long turn it may stop with a list of remaining work, an offer to continue or an ordinary obstacle. This is more common at low and medium effort, and medium is the default in Claude Code [A08].
- What a text says about ownership steers it strongly. Told that the codebase was its own, it merged duplicate code in about three quarters of tries and made changes nobody asked for. A scope rule did not cancel this [A09].
- It delegates readily where a prompt invites it, and rarely on short tasks with a minimal subagent tool [A10].

## Docs for it

- Write a limit as "ask before X", with the reason. Keep absolute wording for what has no exception at all.
- Name the exact action that needs approval, and next to it the routine steps that do not.
- Change or delete an old caution instead of adding another one. If its reason is gone, remove it and say so in the report.
- Say what finished means and which stops are valid. Separate ordinary obstacles, which it should work through, from deliberate blocks, which it should leave and report.
- Keep the approvals close to the text about finishing, so that "carry on" is not read as permission (inference).
- Leave out "you own this code" and "you are the maintainer". If restructuring is wanted, name the area.
- Say when delegation pays off, and remove lines that require it. In a small vendor test with Claude 5 models, a required specialist raised cost by about half compared with only offering it [A10].

## Skills for it

- Open with the outcome and the proof. Use numbered steps only where order matters.
- Give a long skill a completion condition and a short list of valid reasons to stop.
- Search the draft for "never", "always" and "stop at the first error". Each one kept needs its scope, its exception and a reason.
- Do not ask it to write out its reasoning, which can trigger a refusal. Asking for evidence or a short explanation is fine [A29].
- Keep limits, the proof and the stops in the first part. After compaction only the first 5,000 tokens of a skill return [A24].

## Host facts

- Claude Code reads `AGENTS.md` by itself only when no `CLAUDE.md` exists in or above the folder [A22]. Always import it with `@AGENTS.md`.
- The model's exact id is in its system prompt, so a list "model id, file" works for it [H31].
- It reads skills from `.claude/skills/`, not from `.agents/skills/` [A22]. A personal skill wins over a project skill of the same name [A27].
- Subagents load `CLAUDE.md` as well, except the built-in Explore, Plan and web-fetch agents [A28]. Each line is paid for again in every subagent that loads it.

## Not known

No source measures how many rules it can hold, or how it reads `AGENTS.md` compared with other models. The figures above are the vendor's own, partly from small simulated tasks.
