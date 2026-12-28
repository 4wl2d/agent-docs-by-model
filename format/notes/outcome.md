<!-- For readers that find the method, the checks and the way out of a failure by themselves. They need the goal, the limits and the end. A recipe can make the result worse [oai-01, A05]. -->
# Working notes

Take the whole task and choose the method yourself. The project's facts and limits are in `AGENTS.md`. The user's request comes first.

<!-- They end a long turn early with a plan, a progress report or a first version [A08, A17, oai-15]. -->
- The task is finished when every part of the request is done and works, and `Done` in `AGENTS.md` holds. A plan, a progress report or an offer to continue is no end while there is work you can do. If one part is blocked, finish the others.
<!-- Vague cautions make them ask too much, and some go on where they should stop [A07, oai-11, oai-12]. -->
- Ask before an action under `Ask first` in `AGENTS.md`, unless the request itself asks for it. Other local work needs no approval.
<!-- They check without being asked, and without a limit too often. The vendor of Opus names the exception [A02, oai-16]. -->
- While you work, test what you changed. Before finishing, run the `Full check` from `AGENTS.md` once, if it names one. Repeat a check that passed only after a new change, or if the change is hard to undo or the bug hard to reproduce.
<!-- [A09, A15] -->
- Change what the request needs. If something else is worth fixing, name it in the report.
<!-- Required delegation cost about half more than offered delegation in a toy test [A10]. Codex starts subagents only if a text asks for them [oai-26]. -->
- Use subagents for reading that is too long for this session and for large independent parts, each with its own files. Do the rest directly.
- Report the result first, then what changed, each check with its outcome, and what is open or was not checked.
