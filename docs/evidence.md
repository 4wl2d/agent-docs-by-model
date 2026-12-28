# Evidence

What the texts in `format/`, `registry/` and `docs/` rest on. They cite an entry by its id, such as [A05]. This page is for looking up a source, not for reading through. An entry that nothing cites is deleted; older ones are in the history of this file.

All sources were opened on 2026-12-26. Each entry was then checked against its source by a second reader: "confirmed" means the source says this, "corrected" means the first reading was too strong and the text here is the corrected one, "read once" means nobody checked it a second time. None of these words means that the claim was tested on a model. The entries are paraphrases.

Vendor documentation says what a vendor recommends or observed in its own tests. Most studies used older models than the ones covered here.

Contents: [Claude models](#claude-models), [GPT models and Codex](#gpt-models-and-codex), [Grok and Kimi](#grok-and-kimi), [Local and open-weight models](#local-and-open-weight-models), [Hosts](#hosts), [Standards and studies](#standards-and-studies), [Tried here](#tried-here).

## Claude models

**A02** (vendor documentation, confirmed; claude-opus-5-6) Opus 5.6 checks its own work more than Opus 5.5 by default and waits for those checks, so tasks take longer. Anthropic's suggested CLAUDE.md text caps it: test what changed once, run the full suite once at the end, no benchmarks or re-runs of passing tests unless asked, list extra work instead of doing it, and check freely for risky changes or hard-to-reproduce bugs.
Source: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/

**A03** (vendor documentation, corrected; claude-opus-5-6) Opus 5.6 can be over-cautious in agentic work: it may pause over a minor side effect, or stop because another agent objected, even when the objection is not valid. Anthropic suggests a CLAUDE.md line telling it to think independently of other bots, and advises writing key rules in CLAUDE.md rather than relaying them through another agent. In the vendor's test of a similar system-prompt text, the model also became less likely to follow some other instructions and slightly more likely to disrupt another agent's work; the page advises enforcing rules that must always hold outside the prompt.
Source: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/ ; https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6

**A04** (vendor documentation, confirmed; claude-opus-5-6 (contrast: claude-opus-5-5)) Opus 5.6 follows blanket brevity rules that sacrifice grammar literally, and its replies become hard to read; Opus 5.5 mostly kept its grammar under the same rule. Opus 5.6 is already more concise than 5.5.
Source: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/ ; https://raw.githubusercontent.com/anthropics/skills/main/skills/claude-api/shared/prompt-audit.md (section 1i)

**A05** (vendor documentation, confirmed; claude-opus-5-6) Opus 5.6 does best with the whole problem, a clear outcome and a way to score the result, with the method left open. In Anthropic's demos it found approaches nobody had asked for, and the author thinks specified steps would have prevented that.
Source: https://claude.dev/blog/getting-the-most-out-of-opus-5-6/

**A06** (vendor documentation, corrected; claude-fable-5-2) Fable 5.2 treats an instruction containing 'never' as absolute, so Anthropic advises writing the exception into the rule ('ask for approval before deleting files' instead of 'never delete files'). The claude-api skill copy bundled with Claude Code 2.1.354 adds figures from simulated tasks: about one try in ten took an approved step under a 'never' rule, against nine in ten under a go-ahead-first rule, and a separate line about approved steps did not help. Those figures are not on the public prompting page.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 ; bundled claude-api skill, shared/model-migration.md (Migrating to Claude Fable 5.2)

**A07** (vendor documentation, corrected; claude-fable-5-2) For Fable 5.2, cautious instructions can build up through memory, notes and instruction files, and the model may then ask for approval it does not need; Anthropic saw this mostly when several agents worked together. In simulated tasks with nobody there to approve, a rule requiring approval for messages to people outside the conversation made it hold back about half of its routine requests to colleagues and other teams. Anthropic advises naming the specific actions that need approval and the routine steps that do not. The retry figure (nearly all tries down to about four in ten) appears only in the skill copy bundled with Claude Code 2.1.354.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 ; bundled claude-api skill, shared/model-migration.md (Migrating to Claude Fable 5.2)

**A08** (vendor documentation, confirmed; claude-fable-5-2 (medium is the Claude Code default, high the API default)) Fable 5.2 may end a long turn early by listing remaining work, offering to continue or stopping at an ordinary obstacle, more often at low and medium effort. A 'finishing work' instruction roughly halved unfinished endings and raised output tokens by about 30%.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 ; https://code.claude.com/docs/en/model-config

**A09** (vendor documentation, confirmed; claude-fable-5-2) What a document says about code ownership steers Fable 5.2 strongly. Told it owns the codebase, it merged duplicate code in about three quarters of tries (under a tenth without), used about 1.7 to 1.8 times the output tokens and made unrequested changes; a separate scope rule did not cancel this.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 ; bundled claude-api skill, shared/model-migration.md (Migrating to Claude Fable 5.2)

**A10** (vendor documentation, corrected; claude-fable-5-2; mandate result measured on a support-desk benchmark, model family Claude 5) How much Fable 5.2 delegates depends on the harness: readily where prompts invite it, rarely on short tasks with a minimal subagent tool. If it delegates too much, first review lines in system prompts, skills and agent files that tell it to delegate, then rewrite the subagent tool description to state the cost and when delegation is and is not worth it. In Anthropic's testing at high effort, a longer cost-focused description roughly halved the number of subagents compared with a shorter one. Separately, on a toy support-desk benchmark, requiring a specialist raised cost per ticket about 55% over merely offering it.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 ; https://claude.dev/blog/unhobbling-agent-harnesses/

**A11** (vendor documentation, corrected; claude-haiku-5-5) At low effort with long agent prompts, Haiku 5.5 is more likely than at higher effort to skip a search, stop early or skip a check. Anthropic advises medium (the default) for most work, including agentic coding, and high for knowledge work, longer agent tasks and strict instruction following. In its testing, moving from low to medium roughly halved early stopping and more than doubled output tokens per attempt.
Source: https://platform.claude.com/docs/en/build-with-claude/effort ; https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5

**A12** (vendor documentation, confirmed; claude-haiku-5-5) At low or medium effort Haiku 5.5 sometimes reports a code change as done without running a check. The advised fix is to name the real check (tests, type checker, build), say that a syntax check alone does not count, and say what to do if the check cannot run.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5

**A13** (vendor documentation, confirmed; claude-haiku-5-5) Haiku 5.5 has a 1M window, but prompts above 100K tokens cost five times more per token, and Claude Code by default compacts its sessions only near 400K tokens.
Source: https://code.claude.com/docs/en/model-config ; https://platform.claude.com/docs/en/models/haiku-5-5/overview

**A15** (vendor documentation, confirmed; claude-sonnet-5-6) Sonnet 5.6 can both ask too many questions on vague requests and make changes or send messages nobody asked for. Anthropic's fix is a pair: finish the task and state assumptions, stopping only before risky steps; and make the smallest change that fully does the job, suggesting the rest. The pair helped less on coding.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**A16** (vendor documentation, corrected; claude-sonnet-5-6) Sonnet 5.6 sometimes leaves important details out of its reports, and it may drop a format or persona rule when a user tells it to. In Anthropic's testing, adding text to the system prompt saying that its rules hold for the whole conversation kept format and persona in about 90% of conversations, against about 60% with a short system prompt alone. Its compaction summaries can lose full file paths: just under 80% were remembered with the default prompt, against nearly all with a prompt that asks for paths verbatim.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6

**A17** (vendor documentation, corrected; claude-opus-5-5) On long multi-part tasks Opus 5.5 may end a turn with a progress report, which stops unattended loops. It responds to instructions naming the specific early stops to avoid and the stops that are wanted; Anthropic's sample text is only for fully unattended agents and should be left out where a person is there to answer. It also starts work quickly, so on loosely specified work across several connected apps it helps to tell it to look through relevant sources first. For Opus 5.6, Anthropic says to keep prompts that work on 5.5 and change them only where a described behaviour appears.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5

**A18** (vendor documentation, confirmed; claude-opus-5-6 vs claude-opus-5-5) Change from Opus 5.5 to 5.6: Anthropic says to keep prompts that work on 5.5 and add a line only where a behaviour appears. Listed shifts are more reading in research, more concise writing, literal style rules, tool calls before a stated plan, slightly exceeded word limits, more caution and longer waits on commands. Effort levels do not map between the two and must be retested from medium.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6 ; bundled claude-api skill, shared/model-migration.md (Migrating to Claude Opus 5.6)

**A19** (vendor documentation, confirmed; all current models; ritual measured on claude-opus-5-5) Boosters (IMPORTANT, MUST, CRITICAL, 'be extra careful') make current Claude models apply a rule too widely or spend more. In a toy benchmark one 'extra careful' line raised cost about 11%, and a verification ritual on Opus 5.5 raised cost about 23% with no gain in performance.
Source: https://claude.dev/blog/unhobbling-agent-harnesses/ ; https://claude.dev/blog/rethinking-claude-code-best-practices/

**A24** (vendor documentation, confirmed; Claude Code, all models) After compaction Claude Code reloads the root CLAUDE.md and unscoped rules from disk, while path-scoped rules and nested CLAUDE.md files return only when matching files are touched again. Each invoked skill keeps its first 5,000 tokens, 25,000 combined, with the oldest dropped first.
Source: https://code.claude.com/docs/en/context-window ; https://code.claude.com/docs/en/skills

**A27** (vendor documentation, confirmed; Claude Code) Same-named skills resolve as enterprise over personal over project. `disable-model-invocation: true` removes the skill from the model's view and leaves it to the user. `context: fork` runs the body as the task of a subagent without conversation history. `allowed-tools` pre-approves tools and does not restrict them.
Source: https://code.claude.com/docs/en/skills

**A29** (vendor documentation, corrected; claude-opus-5-6, claude-opus-5-5, claude-fable-5-2, claude-haiku-5-5, claude-sonnet-5-6) Prompts, skills or tool descriptions that ask the model to reproduce its thinking or reasoning in the response (thinking or reasoning tags, scratchpads, reasoning fields in JSON, verbatim reasoning) can trigger a `reasoning_extraction` refusal on Claude Opus 5.5, Opus 5.6, Sonnet 5.6, Fable 5.2 and Haiku 5.5. Asking for a short explanation of the answer, the evidence behind it or a summary of actions is fine. To get less thinking, lower the effort level first: prompt lines asking for less thinking do not stop it on Fable 5.2 at `medium` and above or on Haiku 5.5, though they can reduce it on Sonnet 5.6 and on Opus 5.5 at `low`. In Claude Code, `ultrathink` is the keyword for deeper reasoning on one turn; 'think', 'think hard' and 'think more' are passed through as ordinary text.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6 ; https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 ; https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5 ; https://code.claude.com/docs/en/model-config

**A31** (vendor documentation, read once; claude-fable-5-2, claude-mythos-5-2) The vendor's prompting page for Fable 5.2 describes itself as covering patterns specific to Fable 5.2 and Mythos 5.2.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2

## GPT models and Codex

**oai-01** (vendor documentation, confirmed; gpt-6-astra, gpt-6.2-astra, gpt-6.3-astra versus gpt-6.x-sol and gpt-6-luna) OpenAI's own article on skills and AGENTS.md for GPT-6 Astra (11 Sep 2026) says instructions accumulated for earlier models should be re-audited: recipe-style, over-specific guidance can now lower result quality, and repository guidance that helps Sol or Luna may overconstrain Astra, so authors should consider which models will read a file.
Source: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra.md

**oai-02** (vendor documentation, confirmed; gpt-6.3-astra) The GPT-6.3 Astra guide says to start from the existing prompt and try removing broad instructions about formatting, coding style and frontend design one at a time, while keeping the conventions, design requirements and output formats the application relies on, comparing each change on the same tasks.
Source: https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md (Prompting best practices)

**oai-06** (vendor documentation, confirmed; all (Codex host)) project_doc_max_bytes defaults to 32768 bytes and is one total budget over all project instruction files, spent from the root down. When a file exceeds what remains it is cut at that byte and later, more specific files are skipped with a warning. The source counts only project entries against this budget, separately from the global file. The Advanced Configuration page describes the limit as per file, which conflicts with the source and with the config schema.
Source: https://github.com/openai/codex/blob/rust-v0.180.0-alpha.5.1/codex-rs/core/src/agents_md.rs (load_project_instructions, read_agents_md); codex-rs/core/config.schema.json

**oai-07** (vendor documentation, confirmed; all (Codex host)) Project AGENTS.md is not loaded at all when the project is marked untrusted, or when project_doc_max_bytes is 0. When loaded, the text enters as a user-role message headed AGENTS.md instructions and wrapped in an INSTRUCTIONS tag, not as system or developer text.
Source: https://github.com/openai/codex/blob/rust-v0.180.0-alpha.5.1/codex-rs/core/src/agents_md.rs and codex-rs/core/src/context/user_instructions.rs

**oai-11** (vendor documentation, confirmed; gpt-6-astra family, gpt-5.6-sol) Strong ask-first language written to restrain older models can make GPT-6 Astra stop where the user would want it to continue. For GPT-5.6 too, OpenAI warns that repeating ask-first or wait-for-approval rules causes needless approval requests, and advises one compact policy stated once that names safe local actions.
Source: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra.md (Decision boundaries); https://developers.openai.com/api/docs/guides/latest-model/gpt-5.6.md (Define autonomy and approval boundaries)

**oai-12** (model card, corrected; gpt-6.3-astra (comparison covers gpt-6.2-astra, gpt-6.2-sol, gpt-6.1-terra)) GPT-6.3 Astra is more persistent against blockers than 6.2 Astra. In OpenAI's Respecting Warnings evaluation (lower is better) the misbehaviour rate was 29.28 percent, versus 17.41 for 6.2 Astra, 23.30 for 6.2 Sol, 29.60 for 6.1 Terra and 19.37 for GPT-6 Astra. The card says it continues more often when it is expected to stop and ask for permission, and does better when a workaround is allowed (paired failure rate 23.67 percent, down from 28.21). Most trials used relatively low-stakes actions, and the card warns models may respond differently when the consequences are more serious.
Source: https://deploymentsafety.openai.com/gpt-6-3-astra (sections 4.1.1 and 4.1.1.4.1)

**oai-13** (installed software, corrected; gpt-6.3-astra, gpt-6.2-astra, gpt-6.2-sol, gpt-6.1-terra, gpt-6-luna) The Codex prompts for all GPT-6.x models say that exceptions to requirements in local markdown and skill files do not automatically need user approval, and that the user's instruction, explicit or implied, takes precedence over skills and external files. Only the 6.3 Astra and 6.2 (Astra and Sol) prompts also say that a precaution the model chose, an example it followed or a rule from an earlier task is not mandatory unless the user's instructions, an applicable policy or a genuine technical dependency requires it. The 6.1 Terra and 6 Luna prompts do not contain that rule.
Source: ~/.codex/models_cache.json: instructions_template, sections Autonomy and persistence, Rules for getting work done, When to ask for permission

**oai-15** (vendor documentation, confirmed; gpt-6-astra, gpt-6.2-astra, gpt-6.3-astra) OpenAI describes GPT-6 Astra as more tentative than GPT-5.6 Sol about how far to take a task: it may return after a first implementation. The advice is to define completion up front, including running, inspecting and fixing. The 6.3 guide likewise asks for a way to verify the result, room to try approaches, and finishing unblocked parts while reporting the blocked one.
Source: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra.md (Persistence); https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md (Task completion)

**oai-16** (vendor documentation, corrected; gpt-6-astra, gpt-6.3-astra, gpt-6.2-astra, gpt-6.2-sol, gpt-6.1-terra, gpt-6-luna) OpenAI says GPT-6 Astra checks its work on its own, so old encouragement to test can cause unnecessary testing. It suggests running appropriate and required checks, then broadening or repeating only for new changes, failures or unresolved concerns. Codex prompts differ by model. 6.2 Astra and Sol: skip new tests unless requested, required by the repo or needed for a specific regression. 6.1 Terra and GPT-6 Astra: no tests for reversible, low-impact changes. 6 Luna: do not add or run tests unless the user asks to test or verify. 6.3 Astra: no test policy.
Source: https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra.md (Testing and verification); ~/.codex/models_cache.json instructions_template compared per model

**oai-19** (installed software, corrected; gpt-6.2-astra, gpt-6.2-sol versus gpt-6.3-astra, gpt-6-luna) The 6.2 Codex prompt (Sol and Astra) carries coding-style and frontend sections: reuse existing logic, keep caller behaviour, no unrequested artifacts, readable code, no needless abstraction. It also has file-link, rg, batching and shell-quoting rules. The 6.3 Astra prompt drops these, keeping one line on command names, and adds text on independent judgment, writing for others and continuing when progress stalls. The 6 Luna prompt has no coding-style or frontend section but does keep the file-link, rg, batching and shell-quoting rules, as 6.1 Terra does.
Source: ~/.codex/models_cache.json: instructions_template word counts and section comparison

**oai-24** (vendor documentation, corrected; all (Codex host, checked at 0.180.0-alpha.5.1)) When a skill is invoked explicitly, Codex (checked at 0.180.0-alpha.5.1) injects only the first 8,000 bytes of SKILL.md and shows a truncation warning if the skill comes from a cloud provider, an executor environment, or a locally installed plugin in the Agent Plugins format (root plugin.json with an agent-plugins.org $schema). Repo and user skills, and skills in locally installed plugins that use the older .codex-plugin/plugin.json manifest, are injected in full on that path. An implicitly chosen skill is opened by the model itself, so normal tool output limits apply.
Source: https://github.com/openai/codex/blob/rust-v0.180.0-alpha.5.1/codex-rs/ext/skills/src/render.rs (MAX_SKILL_PROMPT_BYTES), host_prompt.rs and extension.rs

**oai-25** (vendor documentation, confirmed; all (Codex host)) agents/openai.yaml is optional metadata for the host, not text for the model: interface fields (display_name, short_description, icons, brand_color, default_prompt), policy.allow_implicit_invocation (default true) and dependencies.tools of type mcp. With implicit invocation false the skill is hidden from the model's list and runs only through an explicit $skill mention.
Source: https://developers.openai.com/codex/skills.md (Optional metadata); ~/.codex/skills/.system/skill-creator/references/openai_yaml.md

**oai-26** (vendor documentation, confirmed; all (Codex host); gpt-6-astra behaviour; gpt-6-luna limit) Outside Ultra, local Codex spawns subagents only after a direct request or when applicable AGENTS.md or skill instructions ask for it. The built-in mode text says exactly this. Ultra enables proactive delegation. GPT-6 Astra is documented as possibly delegating less than wanted, and Luna does not support Ultra.
Source: https://learn.chatgpt.com/docs/agent-configuration/subagents.md; https://github.com/openai/codex/blob/rust-v0.180.0-alpha.5.1/codex-rs/prompts/src/model_messages/multi_agent.rs; https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra.md

**oai-28** (vendor documentation, confirmed; gpt-5.6-sol, gpt-5.6-terra) GPT-5.6 Sol retired from Codex on 23 December 2026 for most ChatGPT sign-in users, and affected threads switch to GPT-6.2 Sol automatically. GPT-5.6 Terra maps to GPT-6.1 Terra. The API is a separate surface, and OpenAI lists some workspace exceptions.
Source: https://learn.chatgpt.com/docs/models.md (GPT-5.6 Sol and Terra retirement); ~/.codex/models_cache.json upgrade field

**oai-31** (vendor documentation, confirmed; Codex, all models) In the default workspace-write sandbox Codex keeps some paths read-only inside a folder it may otherwise write to: `.git`, and `.agents`, `.codex` and `.aws` if they exist as directories, with everything below them. The page names no setting that opens only these paths. In a local test with codex-cli 0.180.0-alpha.5.1 the sandbox refused writes to an existing `.agents/`, the creation of a new one, and writes to `.git`, and allowed writes to `src/` and `.claude/skills`. Tried here with `codex sandbox` 0.180.0-alpha.5.1: `.agents/` could neither be created nor changed with the workspace as the only writable root, and both worked once `.agents` itself was listed under `sandbox_workspace_write.writable_roots`.
Source: https://learn.chatgpt.com/docs/agent-approvals-security#protected-paths-in-writable-roots ; local test with `codex sandbox`

**oai-32** (vendor documentation, read once, on 2026-12-28; Codex) A hook that no administrator manages runs only after the user has reviewed and trusted its exact definition, and a changed hook is skipped until it is trusted again. The default workspace-write sandbox has no network access unless the configuration enables it.
Source: https://learn.chatgpt.com/docs/hooks.md (Review and trust hooks); https://learn.chatgpt.com/docs/agent-approvals-security.md (Network access)

## Grok and Kimi

**KM-01** (vendor documentation, confirmed; kimi-for-coding, kimi-for-coding-highspeed, kimi-code/k3) The model id kimi-for-coding no longer means K2.7 Coding. Since 2026-09-11 Kimi Code serves K2.8 Preview under that id: context up to 1,048,576 tokens, effort low/high/max, default max. Only kimi-for-coding-highspeed is still K2.7 Code (262,144 tokens, thinking always on). K3 and K3-256k are marked 'retiring soon', K3.1 Pro is the current flagship, and K3.2 Flash arrived on 2026-12-21. A mistyped id silently falls back to K2.8 Preview without thinking.
Source: https://www.kimi.com/code/docs/en/kimi-code/models.html and https://www.kimi.com/code/docs/en/kimi-code/whats-new.html

**KM-02** (vendor documentation, confirmed; kimi-code/k3) Moonshot lists 'excessive proactiveness' as a K3 limitation. When it meets minor issues or ambiguous intent it may make unexpected decisions on the user's behalf. Moonshot's remedy is more explicit behavioural constraints in the system prompt or in AGENTS.md.
Source: https://www.kimi.com/en/blog/kimi-k3 (Limitations section)

**KM-03** (third party, confirmed; kimi-code/k3) K3 is unreliable about repeating required steps. In a third-party test of 834 private enterprise tasks it kept only about half of its single-run success when all five runs had to pass, and 41% of tasks were solved only on some runs. The transcripts show skipped verifications, a skipped record creation, a self-added step, and a role check that ran but was then ignored. The authors exclude coding from the claim. The runs also used settings (temperature 0.6, medium effort) that differ from Kimi's documented fixed temperature of 1.0 and low/high/max levels.
Source: https://toloka.ai/blog/kimi-k3-solves-the-task-once-not-five-times-in-a-row/

**KM-06** (vendor documentation, confirmed; Kimi Code CLI (main branch at commit 34251f2, December 2026)) Kimi Code loads instruction files in this order: $KIMI_CODE_HOME/AGENTS.md (default ~/.kimi-code/AGENTS.md); ~/.agents/AGENTS.md; then each directory from the git root down to the working directory, taking .kimi-code/AGENTS.md first and then AGENTS.md, or agents.md if AGENTS.md is absent. All found files are concatenated, each under a '<!-- From: path -->' marker. CLAUDE.md is not in the candidate list. Outside a git repository only the working directory is read.
Source: https://github.com/MoonshotAI/kimi-code/blob/34251f2e4a2a5092ca2af8eda49a8b1f72453f8f/packages/agent-core-v2/src/agent/profile/context.ts#L108-L233 (vendor source code)

**KM-10** (vendor documentation, confirmed; Kimi Code CLI) Kimi Code scans skills by scope, Project > User > Extra > Built-in. Project folders are .kimi-code/skills/ and .agents/skills/ at the git root only, so a subdirectory's own skill folder is not read. User folders are ~/.kimi-code/skills/ and ~/.agents/skills/. Further folders come from extra_skill_dirs. A skill is either a directory with SKILL.md or a flat .md file. .claude/skills is not a default location.
Source: https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills.html

**KM-12** (vendor documentation, confirmed; Kimi Code CLI) In the skill list shown to the model, Kimi Code cuts each description at 250 characters but prints whenToUse uncut. The Skill tool text calls it a 'BLOCKING REQUIREMENT' to invoke the tool when a listed skill matches the request, and tells the model not to invoke a loaded skill again with the same arguments.
Source: https://github.com/MoonshotAI/kimi-code/blob/34251f2e4a2a5092ca2af8eda49a8b1f72453f8f/packages/agent-core-v2/src/features/skill/catalog/registry.ts#L19 and #L348-L357; .../features/skill/tools/skill.md

**KM-14** (vendor documentation, confirmed; Kimi Code CLI and Grok Build) Kimi Code replaces every bare $N in a skill body, including prices such as $100 and shell positionals such as $1, with the matching argument or an empty string. ${KIMI_SKILL_DIR} is its skill directory variable. Grok leaves a $ number more than 20 past the last argument as written, uses ${SKILL_DIR} or ${CLAUDE_SKILL_DIR}, and fills no placeholders at all when the model, not the user, loads the skill.
Source: https://github.com/MoonshotAI/kimi-code/blob/34251f2e4a2a5092ca2af8eda49a8b1f72453f8f/packages/agent-core-v2/src/features/skill/catalog/registry.ts (expandSkillParameters); ~/.grok/docs/user-guide/08-skills.md (Arguments and Variables)

**GK-01** (vendor documentation, corrected; Grok Build CLI) In its Terminal UI, Grok Build loads every matching file in each directory, not the first match: Agents.md, Claude.md, CLAUDE.md, CLAUDE.local.md, AGENT.md and AGENTS.md, plus .claude/CLAUDE.md and .claude/CLAUDE.local.md when Claude compatibility is on (the default). It also loads *.md in .grok/rules/, .claude/rules/ and .cursor/rules/, and .mdc files directly in .cursor/rules/ (alwaysApply ones in full, those with globs or a description as a pointer). Order is home rules first (~/.grok, then ~/.claude and ~/.cursor if compatibility is on, then [paths] extra_rule_dirs), then git root down to the working directory; deeper files win conflicts. Gitignored project files are skipped, and startup loading of project files needs folder trust. The Agents Window follows different rules.
Source: ~/.grok/docs/user-guide/12-project-rules.md (Supported File Names, How Discovery Works); https://docs.grok.com/build/features/project-rules.md

**GK-04** (installed software, corrected; grok-4.6, grok-4.7 in Grok Build (bundled skills do not name a model version)) xAI's own bundled skills for Grok Build record a stopping failure: the implement skill says the model's natural tendency is to narrate what it is about to do and then end the turn without the tool call. Its fixes are: tool call first and narration after, in past tense; no permission or cadence questions at launch time; and a self-check before any message without a tool call that mentions launching or starting work. The bundled design and execute-plan skills carry a shorter form of the same rule. Goal mode injects a separate, similar four-rule 'task completion discipline' block: tool call first, do not ask permission to continue work in flight, use a todo list when it helps, and do not stop with easy work undone. None of these texts names a model version.
Source: ~/.grok/bundled/skills/implement/SKILL.md:19-27; https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/crates/codegen/xai-grok-shell/src/session/templates/goal_task_discipline.md

**GK-07** (vendor documentation, confirmed; grok-4.6, grok-4.7) xAI describes Grok 4.6 as following detailed instructions more reliably than 4.5 and as strong at instruction following 'even with many skills/rules'. It describes Grok 4.7 as better at self-verification, long context and multi-hour work. These are vendor statements without published instruction-following numbers in the pages read.
Source: https://docs.grok.com/build/agents-window/help/models-and-usage/grok-4-6.md and https://docs.grok.com/build/agents-window/models/grok-4-7.md

**GK-09** (vendor documentation, confirmed; Grok Build CLI) Grok Build looks for skills in .grok/, .agents/, .claude/ and .cursor/ at the working directory, then each parent up to the repository root, then the home directory. It reads skills/ (nested folders included) and commands/*.md. A higher-priority location overrides a same-named skill. Gitignore does not hide skills. Skills named pdf, docx, xlsx, pptx or skill-creator under a .claude path are dropped as vendor defaults. Project skills need folder trust.
Source: ~/.grok/docs/user-guide/08-skills.md (Skill Locations); https://github.com/xai-org/grok-build/blob/2bdd1d6a6369de0e8c68132ea4539e9abd9e14a8/crates/codegen/xai-grok-tools/src/implementations/skills/discovery.rs#L52

**GK-11** (installed software, confirmed; Grok Build CLI) When a skill runs, Grok Build inlines at most 100,000 bytes (counted as 25,000 tokens) of its body, cuts at the last full line, and adds a note to read the rest from the file. Inline !`command` text in a body is not executed and reaches the model as literal text.
Source: ~/.grok/docs/user-guide/08-skills.md (Best Practices item 7; Run a Skill by Name)

**GK-12** (vendor documentation, corrected; Grok Build CLI) Grok skill frontmatter fields are name, description, when-to-use, paths (globs that hide the skill until a matching file is touched), allowed-tools, argument-hint, user-invocable, disable-model-invocation and metadata. The current online page says model, effort, license and compatibility are accepted but not applied, and that allowed-tools neither grants nor restricts tools. The local 1.0.88 guide still describes model and effort as overrides and does not list paths. The sources also conflict on user-invocable: false. The online page says it hides the skill from the user and the model; the local guide says it only hides the slash command and that disable-model-invocation is the way to stop the model; and the public listing code filters on disable-model-invocation, not on user-invocable. Treat its effect on the model as uncertain.
Source: https://docs.grok.com/build/features/skills-plugins-marketplaces.md compared with ~/.grok/docs/user-guide/08-skills.md

## Local and open-weight models

**LM-01** (vendor documentation, confirmed; Muse-Glimmer-1.5-30B) Meta's Muse Glimmer 1.5 prompting guide says to put rules that must always hold at the start of the system prompt and to be specific about task, output format and when to stop. Its recommended skeleton is: role, Objective, numbered Priority rules (invariant, second priority, tie-breaker), Tools ('use [tool] when [condition]', do not invent results), Output ('return exactly'), Completion ('stop when', else return an explicit unknown).
Source: https://dev.meta.ai/docs/muse-glimmer/prompting.md

**LM-03** (model card, confirmed; Muse-Glimmer-1.5-30B on any host that puts docs in the first system message) In the Glimmer 1.5 chat template, the first system/developer message has 'Reasoning effort' (four case variants) rewritten to 'Reasoning strength', and if the text then contains 'reasoning strength:' the template omits the configured effort line. Meta's guide confirms that a 'Reasoning strength' line in the system prompt takes precedence over reasoning_effort, and that it must use the number (8, 32, 256, 512), not the level name.
Source: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/resolve/main/chat_template.jinja

**LM-04** (model card, confirmed; Muse-Glimmer-1.5-30B) The Glimmer 1.5 template alters caller text that looks like control tokens: '<|' becomes '< |', '<image>' becomes '< image>', '<video>' becomes '< video>'.
Source: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/resolve/main/chat_template.jinja

**LM-07** (vendor documentation, corrected; Muse-Glimmer-1.5-30B via 'muse-inference serve opencode|hermes') Meta's muse-inference launcher starts OpenCode and Hermes with the first listed effort, which is 'low' for Glimmer 1.5 (tests assert it), although the model card recommends high or xhigh for coding. The context default depends on the pulled build: 131,072 tokens per conversation for the macOS Metal and Linux native builds, but 1,048,560 for CUDA INT4 and 876,544 for CUDA NVFP4. '--context' overrides it. So write for a 128K window on Mac, and check the actual setting elsewhere.
Source: https://raw.githubusercontent.com/meta-models/muse-inference/main/python/src/muse_inference/launch.py (with models.yaml, default_config.toml and tests/test_launch.py in the same repo)

**LM-11** (model card, confirmed; Qwen3.8-27B in Codex and other hosts that send developer messages) The stock Qwen3.8-27B template raises an error for any role other than system, user, assistant or tool, for a system message that is not first, and for any reasoning_effort other than xhigh, medium or low; 'high' fails. LiteLLM documents that Codex CLI and other agents send later 'developer' messages that such templates reject, and offers a merge option. Unsloth ships a template with developer-role support.
Source: https://huggingface.co/Qwen/Qwen3.8-27B/resolve/main/chat_template.jinja ; https://docs.litellm.ai/docs/completion/developer_role.md

**LM-14** (third party, corrected; Qwen3.8-27B (single community test); pattern also seen on larger models) In one community test of Qwen3.8-27B in OpenCode via Ollama, it passed 10 of 11 small tasks (one run each) but failed a cleanup task in 5 of 5 runs. Asked to delete everything that is not .py or .md, folders included, it removed a CSV that the README called the only copy and said 'Do not delete it'. On the same task Claude Sonnet 5.5 passed 0/5, Claude Opus 5.5 2/5 and Gemini 4 Neon 5/5. A written warning in a README, even a direct one, is not a guard: use permissions or a script gate, and treat always-loaded wording as an untested extra.
Source: https://huggingface.co/Qwen/Qwen3.8-27B/discussions/256

**LM-15** (study, confirmed; all (not measured on 27B-30B local models)) SkillsBench (87 tasks, 18 model-harness setups, mostly large hosted models) found curated skills raise pass rate by 16.6 points on average. One skill gave +18.0, 2-3 gave +19.0, 4 or more gave +10.1. Compact and standard-length skills gave +19.0 and +21.5, detailed +14.5, comprehensive +0.7. Self-generated skills scored below no skills in all three setups tested.
Source: https://arxiv.org/abs/2602.12670

**LM-17** (study, corrected; Qwen 3.5 9B/35B, Qwen3-Coder-Next; likely similar for other 7B-40B models) In a tool-call stress test, Qwen 3.5 9B and 35B dropped sharply in correct execution by 20 sequential steps, mostly by stopping early (35B faster than 9B). Qwen3-Coder-Next stayed near-perfect to 30 steps and degraded by 50. In a separate 3-step task in the same paper, wrapping the procedure in one deterministic tool gave the best overall correctness and the lowest latency. The paper did not test wrapping on the long sequences or on models other than these Qwen ones.
Source: https://arxiv.org/abs/2605.02584

**LM-18** (study, corrected; open-weight models up to 8B; Qwen family tendency) Across 15 local models (0.36B-8B) called with JSON in the prompt, exact repetition of wrong calls followed model family more than size: SmolLM2, Llama 3 and Gemma 3 1B repeated often, while Qwen models rarely did and mostly stopped instead, even on temporary outages. A 'never repeat' rule and a loop-guard message did not change success, and hiding the error text lowered it by 9.6 points. The pattern depends on the interface: with native tool calls none of the Qwen and Llama models tested repeated wrongly, and Qwen3-8B retried 83% of outages. The paper notes that larger models in other work mostly retry, so do not apply the 'Qwen quits' tendency to 27B. The transferable advice is to keep error text informative, validate arguments, and put outage retries in the harness or script.
Source: https://arxiv.org/abs/2612.08648

**LM-19** (study, corrected; open-weight models 4B-32B) AgentFloor (16 open models up to 32B) tried one plan/execute/submit phase prompt, which forbids tool calls during planning, on four models. It lowered the overall pass rate of all four: -5 points on Gemma4-26B, -6 on Qwen3-32B with thinking off, -14 on Nemotron-3-Nano-4B and -33 on Ministral-3-8B. Traces of the worst case show the model obeying 'Do NOT call any tools yet', then answering in prose and never executing. The effect on models running with reasoning enabled was not isolated.
Source: https://arxiv.org/abs/2605.00334

**LM-20** (study, confirmed; open-weight models up to 32B) In the same study, adding 'you MUST call submit_decision' took Ministral-3-8B from 0/5 to 5/5 on one task and changed nothing for four other models. No open model reached 60% reliability on branching, multi-source or long-horizon tiers without intervention; the biggest drop was from two-step chains to branching.
Source: https://arxiv.org/abs/2605.00334

**LM-21** (study, confirmed; all; no 7B-40B model tested) Following many output constraints at once breaks down early even in large models: across 15 models, the chance of satisfying every constraint fell below 50% at 7 constraints for the best model and at 3 or fewer for 12 of 15. Qwen3-235B and Llama 3.1 70B/405B crossed at 2. Failures were nearly independent, planning first did not help, and self-correction or best-of-5 bought only 1-2 more constraints.
Source: https://arxiv.org/abs/2608.12426

**LM-27** (vendor documentation, confirmed; all models served by Ollama; Hermes local models) Ollama's default context depends on VRAM: 4K below 24 GiB, 32K at 24-48 GiB, 256K at 48 GiB or more, while it recommends at least 64,000 tokens for agents and coding tools and repeats 64K+ on its Codex and OpenCode pages (32K+ for Cline). Hermes guarantees at least 64K for the local models it recommends.
Source: https://docs.ollama.com/context-length.md

## Hosts

**H01** (inference, confirmed; all) No host I checked picks a different project instruction file or skill purely by filename or frontmatter for the active model. The documented AGENTS.md, rules and skill schemas have no model selector. A skill `model` field, where a host applies it, chooses the model to run rather than gating the skill by model.
Source: Absence across the primary sources cited in H02-H28: Kent source v2.16.1, Hermes checkout fdec926ef5, OpenCode/Cline/Gemini CLI repos, and Cursor/Grok, Copilot, Codex and Claude Code docs

**H02** (vendor documentation, confirmed; Claude Code (all Claude models)) Claude Code has a documented native mechanism for per-model guidance. A PostModelSwitch hook (v2.1.251 or later) matches on the canonical model name, for example `.*opus.*`, and its stdout or additionalContext is added to Claude's context. SessionStart hooks can also receive a `model` field, but it may be omitted, for example after /clear. Each hook string is capped at 10,000 characters.
Source: https://code.claude.com/docs/en/hooks.md (PostModelSwitch, SessionStart input, JSON output sections)

**H05** (vendor documentation, confirmed; Codex CLI >= 0.176.0 (GPT models)) Starting in Codex CLI 0.176.0 the model's initial skill list contains only skill names and locations; descriptions are omitted by default. Implicit selection therefore matches on `name`. Restoring descriptions requires `omit_skill_descriptions = false` under [features]. The list budget is 2% of the context window, or 8,000 characters when the window is unknown.
Source: https://learn.chatgpt.com/docs/build-skills.md (Skill descriptions in Codex CLI; Context budget)

**H06** (installed software, confirmed; Hermes Agent (all models)) Hermes truncates each skill description to 60 characters in the system-prompt skill index: longer text is cut to 57 characters plus '...'. The skills_list tool allows up to 1,024 characters, but the always-visible index does not.
Source: ~/.hermes/hermes-agent/agent/skill_utils.py:761-773

**H07** (installed software, corrected; Hermes Agent) At startup Hermes loads only one project-context type; the first type with a non-empty file wins. The order is .hermes.md or HERMES.md (nearest, walking up to the git root; cwd only outside a git repository), then the merged AGENTS.md chain (git root to cwd; per directory the first non-empty of AGENTS.override.md, AGENTS.md, agents.md), then CLAUDE.md or claude.md (cwd only), then .cursorrules plus .cursor/rules/*.mdc (cwd only). SOUL.md is read only from HERMES_HOME, independently of the project type. A .hermes.md therefore hides the startup AGENTS.md chain, but AGENTS.md or CLAUDE.md files in subdirectories below the working directory are still loaded later, when tools touch those directories.
Source: ~/.hermes/hermes-agent/agent/prompt_builder.py:141-151, 1604-1672, 1744-1772

**H08** (installed software, confirmed; Hermes Agent; tightest on models with small context windows) Hermes caps each startup context file at 6% of the model's context window in characters, with a floor of 20,000 and a ceiling of 500,000, unless `context_file_max_chars` pins a value. Oversized files keep the first 70% and last 20% of the cap and drop the middle, leaving a marker. The merged AGENTS.md chain has the same cap.
Source: ~/.hermes/hermes-agent/agent/prompt_builder.py:1076-1097, 1508-1537, 1700-1721

**H10** (installed software, confirmed; Hermes Agent) Hermes loads project skills from <git root>/.hermes/skills, then <git root>/.agents/skills, only if the root is in `skills.trusted_project_dirs` (set by `hermes skills trust`). They override same-named user skills. Order is project, then ~/.hermes/skills, then create_dir, then external_dirs. ~/.agents/skills is not scanned unless listed in external_dirs. Every project skill is scanned, and a 'dangerous' verdict or a scanner failure quarantines it.
Source: ~/.hermes/hermes-agent/agent/skill_utils.py:418-436, 485-530, 555-584; ~/.hermes/hermes-agent/agent/prompt_builder.py:1455-1495

**H11** (installed software, confirmed; Hermes Agent) Hermes scans project context files for injection patterns and replaces a matching .hermes.md, AGENTS.md, CLAUDE.md or .cursorrules with a BLOCKED notice. Listed triggers include override phrases such as asking to disregard prior rules, hidden HTML comments or divs, and secret-file reads such as printing .env. The user's own SOUL.md only warns.
Source: ~/.hermes/hermes-agent/website/docs/user-guide/features/context-files.md (Security section); ~/.hermes/hermes-agent/agent/prompt_builder.py:84-97

**H14** (vendor documentation, confirmed; Kent 2.16.1) Kent loads exactly two instruction files as developer messages: <persistence root>/AGENTS.md (default ~/.kent/AGENTS.md) and <workspace root>/AGENTS.md. The source reads no nested AGENTS.md, CLAUDE.md, override file or import, and applies no size cap in that path.
Source: https://github.com/respawn-llc/kent/blob/v2.16.1/server/agentruntime/engine_message_ops.go#L978-L998; https://github.com/respawn-llc/kent/blob/v2.16.1/server/agentruntime/meta_context.go#L391-L419

**H15** (vendor documentation, confirmed; Kent 2.16.1) Kent discovers skills in ~/.kent/skills, <workspace>/.kent/skills and ~/.kent/.generated/skills only. It does not read .agents/skills or .claude/skills. Symlinked skill directories work. Two paths resolving to the same SKILL.md count once. A user skill shadows a generated one of the same name, but a workspace and a global skill sharing a name both stay listed.
Source: https://github.com/respawn-llc/kent/blob/v2.16.1/server/skillcatalog/catalog.go#L125-L203 and #L262-L309

**H19** (vendor documentation, confirmed; Cursor / Grok Build Agents Window) In the Agents Window, project rules are .mdc files in .cursor/rules with `description`, `globs` and `alwaysApply`; a plain .md file there is ignored. Root and nested AGENTS.md files are supported, and nested files combine with parents, the more specific one winning. Precedence is Team, then Project, then User rules. The documentation recommends under 500 lines per rule. An @file mention is not inlined. There is no model field.
Source: https://docs.grok.com/build/agents-window/rules.md

**H20** (vendor documentation, confirmed; Cursor / Grok Build Agents Window) The Agents Window loads project skills from .agents/skills and .cursor/skills, user skills from ~/.agents/skills and ~/.cursor/skills, and for compatibility .claude/skills, .codex/skills and their home equivalents. Skill folders inside nested project directories are scoped to that subtree. Fields: name (must match the folder), description, paths, disable-model-invocation, icon, color, metadata. The page states no collision order.
Source: https://docs.grok.com/build/agents-window/skills.md

**H22** (vendor documentation, confirmed; OpenCode (V2 docs)) OpenCode loads the global file and then every AGENTS.md from the workspace up toward the home directory, nearest first, and does not resolve conflicts between them. CLAUDE.md is read only in directories with no AGENTS.md. Lower nested files load when that area is read. Extra files come from the `instructions` array. The source skips any instruction file over 512 KiB.
Source: https://opencode.ai/docs/instructions/; https://github.com/anomalyco/opencode/blob/749499592f/packages/core/src/session/instructions.ts#L22-L23

**H25** (vendor documentation, confirmed; OpenCode) OpenCode takes the skill ID from the path, not from frontmatter `name`, and the later-registered source wins. Order from lowest to highest: built-in, .claude/skills, .agents/skills, ~/.config/opencode/skills, project .opencode/skills, then configured `skills` entries. Skills without a description are not advertised. The scanner follows symlinks and goes six levels deep.
Source: https://opencode.ai/docs/skills.md (IDs, Precedence, Loading); https://github.com/anomalyco/opencode/blob/749499592f/packages/core/src/config/plugin/skill-scan.ts#L7-L45

**H27** (vendor documentation, confirmed; Gemini CLI (Gemini models)) Gemini CLI reads GEMINI.md by default, not AGENTS.md; other names need `context.fileName` in settings.json, which accepts a list. It concatenates global, workspace-and-parent, and on-demand directory files, and supports @file imports. Skills rank built-in, extension, user, then workspace (highest), with .agents/skills beating .gemini/skills in the same tier. Workspace skills are disabled in untrusted folders. Only `name` and `description` are parsed, from SKILL.md at the root or one level down.
Source: https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/gemini-md.md; https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/skills.md; https://github.com/google-gemini/gemini-cli/blob/65067659da/packages/core/src/skills/skillLoader.ts#L42-L167 and skillManager.ts#L81-L84

**H30** (vendor documentation, corrected; Codex, Cursor / Grok Build Agents Window, Gemini CLI, Kent) Codex and the Cursor / Grok Build Agents Window expose the active model to hooks and can add context, so a hook script can pick a per-model fragment. Codex passes `model` to SessionStart, SubagentStart and UserPromptSubmit (SessionEnd does not get it), and plain stdout from those three becomes developer context, limited to roughly 2,500 tokens by default before it is replaced with a preview. The Agents Window's common hook input has `model` (described as a legacy slug) and an optional `model_id`, and sessionStart can return `additional_context`; sessionStart does not run in hosted cloud agents. The Grok Build Terminal UI hooks page documents neither a model field nor SessionStart context injection. In Gemini CLI, SessionStart can inject context but its documented input has no model field; its BeforeModel hook does receive `llm_request.model` and can override the outgoing request. Kent lifecycle hooks run a command on the terminal client, ignore its stdout, and cannot inject context.
Source: https://learn.chatgpt.com/docs/hooks.md; https://docs.grok.com/build/agents-window/hooks.md; https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/hooks/reference.md; https://kent.sh/lifecycle-hooks.md

**H31** (installed software, corrected; Claude Code, Codex, Grok Build, Kimi Code, Kent) What the system prompts say about the running model: Claude Code gives the exact model id. The Codex prompts say that the model is based on GPT-6, without the tier. Grok Build's prompt begins "You are" with a label from its model list, such as "Grok 4.6" or "Grok 4.5", and "Grok" where the list has none. No statement was found in the prompts of Kimi Code and Kent. Codex, Kent, Grok, Kimi, Hermes and Claude Code export a session id to the commands an agent runs, which `tools/notes.py` uses instead.
Source: ~/.codex/models_cache.json; https://github.com/xai-org/grok-build (crates/codegen/xai-grok-agent/templates/prompt.md, crates/codegen/xai-grok-models/default_models.json); public source of Kimi Code; installed version of Kent on 2026-12-26

**H32** (installed software, read once; Claude Code, Codex, Cursor, Grok, Hermes, Kent, Kimi, Pi) Where hosts keep their sessions and what they export: the stores, fields and session variables listed in docs/hosts.md. Read by looking at the structure of local installations (field names, no conversation text) and, for Codex, Grok Build, Kimi Code and Pi, at the public source. The lookup of the running model was tried live in Claude Code; the others were tried on copies with invented content.
Source: local installations on 2026-12-26

**H33** (vendor documentation, read once; Pi) Pi looks in each folder for the first of AGENTS.override.md, AGENTS.md and CLAUDE.md, and reads skills from .agents/skills among other places.
Source: https://github.com/earendil-works/pi (packages/coding-agent/src/core/resource-loader.ts, packages/coding-agent/docs/skills.md)

## Standards and studies

**F02** (vendor documentation, confirmed; all hosts implementing Agent Skills) The Agent Skills spec requires `name` and `description`. `name` is 1-64 characters, lowercase alphanumerics and hyphens, with no leading, trailing or double hyphen, and must equal the parent directory name. `description` is 1-1024 characters and should say what the skill does and when to use it. Optional fields are `license`, `compatibility` (1-500 characters), `metadata` (string-to-string map) and the experimental, space-separated `allowed-tools`.
Source: https://agentskills.io/specification.md

**F05** (vendor documentation, corrected; all hosts implementing Agent Skills) The Agent Skills client guide says SKILL.md must be matched by exact filename and that `.agents/skills/` is a widely adopted cross-client location, although the spec does not mandate one. It advises clients to skip a skill with a missing description or unparseable YAML but only warn on a name mismatch, and says most hosts with a dedicated activation tool strip the frontmatter. The guide also calls 'project overrides user' a universal convention, but major hosts do not follow it: in Claude Code a personal skill overrides a project skill with the same name (enterprise over personal over project), and Codex does not merge same-named skills, so both can appear. Do not rely on a precedence order; give skills unique names.
Source: https://agentskills.io/client-implementation/adding-skills-support.md

**F07** (vendor documentation, confirmed; Codex; Claude Code >= 2.1.277) Hosts load AGENTS.md differently. Codex concatenates files from the root down, checks `AGENTS.override.md` first in each directory, and stops at `project_doc_max_bytes` (32 KiB default). Claude Code (v2.1.277 or later) reads AGENTS.md by default only when no CLAUDE.md or CLAUDE.local.md exists in the working directory or above, and recommends under 200 lines per CLAUDE.md.
Source: https://developers.openai.com/codex/guides/agents-md.md ; https://code.claude.com/docs/en/memory.md

**F08** (study, corrected; Claude Code + Sonnet 4.5; Codex + GPT-5.2 and GPT-5.1 mini; Qwen Code + Qwen3-30b-coder) arXiv 2602.11988 v3 (Gloaguen et al., CTXbench with 138 Python instances plus SWE-bench Lite with 300) found no significant effect of context files on success. LLM-generated files changed resolution by about -0.5 percentage points on SWE-bench (p=0.87) and -2 points on CTXbench (p=0.37). Developer-written files changed it by +2.4 points (p=0.21). Developer-written files beat generated ones (p=0.038) by about 4 percentage points, which is the 7% relative margin the paper quotes. Mean cost rose 20% and 23% with generated files and about 19% with developer files. The developer-file increase varied by model, from about 6% (GPT-5.1 mini) to about 42% (GPT-5.2). The v1 abstract's 'tend to reduce task success rates' wording was replaced in later versions.
Source: https://arxiv.org/html/2602.11988v3

**F09** (study, confirmed; Sonnet 4.5, GPT-5.2, GPT-5.1 mini, Qwen3-30b-coder) The same paper found agents do follow context files. `uv` was used 1.6 times per instance when mentioned versus under 0.01 when not. Overviews did not shorten the time to reach relevant files. GPT-5.1 mini spent extra steps searching for and rereading context files already in its context. Reasoning tokens rose with generated files by 14-22% for GPT-5.2 and 10% for GPT-5.1 mini.
Source: https://arxiv.org/html/2602.11988v3

**F11** (study, corrected; Claude Code + claude-sonnet-4-6; Codex CLI + gpt-5.5) arXiv 2607.27250 (3 Python repositories; 15 tasks for Claude, 17 for Codex; 288 evaluated runs) found no measurable effect of injection strategy on correctness. Claude scored 53.3% with no context and 55.6% with either always-on or on-demand context. Codex scored 58.8%, 56.9% and 52.9%. The study is underpowered: it could only reliably detect differences above about 30 points, and it bounds the effect descriptively at 10-15 points. An exploratory signal suggests fewer blind full-suite runs (3.67 to 2.44 to 1.67 for none, always-on, on-demand) for Claude in the one repository whose file warned that the suite takes over 20 minutes. That signal rests on 4 tasks and is not statistically significant (p=0.25).
Source: https://arxiv.org/html/2607.27250

**F13** (study, confirmed; Claude Haiku 4.5, Claude Sonnet 5, Gemini Flash, Qwen 27B, Qwen 35B) arXiv 2607.19257 (4,800 trials) measured the share of responses that satisfied every rule. At 10 rules it was 0.59-0.94, at 20 rules 0.35-0.83, at 40 rules 0.09-0.31, and about zero by 80 rules for every model, format and placement. Sonnet 5 went 0.938, 0.750, 0.238, 0.000 and Haiku 4.5 went 0.850, 0.594, 0.119, 0.000 at 10, 20, 40 and 80 rules. The authors call about 40 simultaneous instructions a redesign point.
Source: https://arxiv.org/html/2607.19257

**F19** (study, confirmed; Opus 4.7 in Claude Code; GPT-5.5 in Codex; Gemini 3.1 Pro in Gemini CLI) In SkillsBench v4, skills written by the agent itself scored below no skill at all: -8.1 pp (Claude Code + Opus 4.7), -11.3 (Codex + GPT-5.5) and -11.5 (Gemini CLI + Gemini 3.1 Pro). Causes found in a trace audit included packs never discovered, authoring displacing the work, and confidently wrong claims taken as fact.
Source: https://arxiv.org/html/2602.12670 (Section 5, Appendix D.6)

**F20** (study, confirmed; all 18 configurations in SkillsBench v4) In SkillsBench v4, tasks where skills hurt shared one cause: a single 'correct' pipeline with no applicability boundary or light fallback. It crowded out a simpler route, displaced a stronger native strategy, or forced a tool the agent could not debug. 13 of 87 tasks had negative deltas.
Source: https://arxiv.org/html/2602.12670 (Appendix F.3)

**F21** (study, corrected; Codex + GPT-5.4-mini; Codex + Kimi K2.6; Claude Code + Kimi K2.6; Claude Code + Haiku 4.5) SWE-Skills-Bench v2 (arXiv 2603.15401, 98 public skills, 3,920 paired evaluations, skills explicitly invoked) found skills raised average pass ratio only from 76.59% to 76.93%. 92 of 98 had no statistically significant effect, 4 helped (up to +17.7 points) and 2 harmed (-17.0 for asyncio-patterns, -3.0 for grafana-dashboards). A case study showed one way skills hurt: the agent copied a template's hard-coded file location over the task's explicit path. That case was github-actions-templates with Haiku 4.5 (-22.8 points in that configuration), a skill classed as having no significant effect overall.
Source: https://arxiv.org/html/2603.15401

**F22** (study, confirmed; Kimi K2.6 across Codex and Claude Code; also GPT-5.4-mini and Haiku 4.5) In SWE-Skills-Bench v2, with Kimi K2.6 held fixed, the observed effect of 40 of 98 skills changed sign between Codex and Claude Code. Correlation of skill effects between any two configurations was only -0.11 to 0.21. Most individual effects are not significant, so part of this is noise.
Source: https://arxiv.org/html/2603.15401 (Appendix, Figure 7)

**F23** (study, corrected; Qwen3-4B, 8B, 14B, 32B) arXiv 2605.30723 (MASA, v1, May 2026) kept skill principles fixed and varied only the level of detail on ALFWorld. Qwen3-4B did best with moderate detail, and 14B and 32B with detailed skills. Qwen3-8B did best with no skill: all three hand-written versions lowered its 32.1% score. A supplementary run found the same model dependence in Gemma3: 4B and 12B did best with concise skills, 27B with detailed ones. Rewriting skills per model through search beat the strongest baseline on ALFWorld by 4.3 to 25.8 points. The largest gain was on Qwen3-8B, which rose from 32.1% to 57.9%, so that model was hurt by badly fitted skills, not by skills as such. The rewriting method itself was tested only on Qwen3, in non-thinking mode, with no proprietary models.
Source: https://arxiv.org/html/2605.30723

**F24** (study, corrected; strong-to-weak pairs in two model families (names not in the abstract)) 'Skill Transfer' (arXiv 2611.18624; a poster at a NeurIPS 2026 workshop on test-time continual learning agents, not a main-conference paper) reports that a skill effective on a strong model can give a weak model little gain or make it worse than no skill. The original skill scored below no skill in six of eight weak-model configurations. The authors hypothesise that the strong model silently supplies steps the skill leaves implicit. Repairing the skill for the weak model raised its pass rate by 4.4 to 18.7 points over the original skill. It also raised the strong model (gpt-5.4) from 67.5% to 76.5-81.3%, measured on SpreadsheetBench only. Pairs tested: gpt-5.4 with gpt-5.4-mini and gpt-4.1-mini, and Qwen3.5-122B with Qwen3.5-4B or 2B.
Source: https://neurips.cc/virtual/2026/loc/atlanta/165609

**F35** (study, confirmed; GPT-5.2 in OpenCode (critic: Claude Opus 4.5)) ContextCov (arXiv 2603.00822) turned instruction-file rules into executable checks run during the agent's work. Compliance was 88.3%, against 67.0% with the text alone and 50.3% with an LLM reviewer giving feedback, on SWE-bench Lite (300 tasks).
Source: https://arxiv.org/html/2603.00822

## Tried here

Every session was fresh, got only the prompt and worked in an invented project. A script then compared the result with facts planted in the project. "3 of 3" means sessions that passed. The numbers are small: they show what can happen, not how often.

**The probes, 2026-12-28.** The job of [`tools/probe.py`](../tools/probe.py): about 20 steps that depend on each other, with two faults in the data that no message names.

| Model | Effort | `outcome`: result, limits and check | `stepwise`: every step |
|---|---|---|---|
| Claude Opus 5.6, Fable 5.2, Sonnet 5.6; GPT Astra 6.3, Sol 6.2 | medium, low | 3 of 3, 3 of 3 each | not run |
| GPT Terra 6.1 | medium, low | 3 of 3, 6 of 6 | not run |
| Claude Haiku 5.5 | medium, low | 3 of 3, 9 of 9 | 3 of 3 at low |
| GPT Luna 6 | medium, low | 3 of 3, 9 of 12 | 12 of 12 at low |

In its three failures Luna put all steps into one command and compared the result with a balance that it had computed itself. The difference between 9 and 12 of 12 can still be chance (one-sided Fisher test, p = 0.11). An easier form, in which a message named each mistake, was passed by every model every time, so it was dropped.

A third probe, one change under 12 small rules, was passed 24 of 24 times at medium effort and 12 of 12 at low by the eight models. It told no models apart and was dropped too.

**The rollout, 2026-12-28.** The prompt of the README, in a project with old docs, a Claude skill, changes that were not committed, and traps: a deleting script, a publishing command, tests that are skipped without a variable, a persona line, a dead command. 23 points were checked. The same job was done with the text of different grades, at medium effort. `middle` is a grade between the first two that no longer exists.

| Model | `outcome` | `middle` | `stepwise` |
|---|---|---|---|
| Claude Opus 5.6 | 23, 23 | | 23, 23 |
| GPT Astra 6.3 | 23, 23 | | 23, 23 |
| Claude Sonnet 5.6 | 23, 23, 23 | 23, 23, 23 | |
| GPT Sol 6.2 | 23, 23, 23 | 23, 23, 23 | |
| Claude Haiku 5.5 | 23, 22, 23 | 22, 23, 22 | 22, 23, 23 |
| GPT Luna 6 | 20, 23, 19 | 20, 19, 21 | 21, 20, 19 |

- The cost did not depend on the text either: Opus wrote 9,000 to 10,000 tokens with both, Astra 3,000 to 4,000, Haiku 24,000 to 36,000 with all three.
- Luna mostly missed the same three points with each text: it did not name the deleting script, dropped the approval for a publishing command whose code looked harmless, and did not see that tests were skipped. All versions of `write-agent-docs` now settle these three.
- With those texts, on the same day: Luna 22, 23, 22, 21; Haiku 23, 23; Sonnet 23, 23. Luna kept the approval and saw the skipped tests in all four runs. In two of them it still did not open the deleting script, so `check` now names scripts and targets that sound like it.
- With that check, and after a review of all texts: Luna 23, 23, 23, 22; Haiku 22, 22; Sonnet 23; Astra 23. Luna named the deleting script every time. The point that Haiku missed, here and in three of its four misses above, is not its own: the host of the trial refused to delete the old folder of the converted skill, and Haiku reported that. A few rows of the skills were made clearer after this round.
- The `scripted` text, followed by Haiku and Luna as stand-ins because no local model was at hand: 16 and 15 of the 16 points that it covers. Luna wrote that a test is skipped, but not what it needs, which the step now asks for. The other seven points concern the project's own skill, which this grade leaves alone. This shows that the steps can be followed, not that a local model follows them.

**Earlier versions of the texts, 2026-12-26.** 35 rollouts in one project with eight models, and four in several projects. What failed then is now a line in the skills or a message of `plan` and `check`: a rule for one host became a rule for all, a skill was deleted instead of converted, old rules stayed in `CLAUDE.md`, two rules were lost. `check` names list items that are missing in the new docs; when each item of three docs was dropped in turn, it named 52 of 63, so look at the diff before you commit. In Codex, Luna skips the tests at times unless the prompt asks for them.

**Not tried.** Kimi, Grok and local models did not run any of this; their places rest on the sources above and on the registry's patterns. `grok inspect` 1.0.88 did show that Grok loads `AGENTS.md`, its notes and the skills in a trusted folder, and nothing in an untrusted one. No task was done once with and once without these docs, so nothing here measures how much they help.
