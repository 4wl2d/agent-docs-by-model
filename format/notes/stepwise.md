<!-- For readers that follow a long written list, but leave out what it does not say [F24], skip a required step in some runs [KM-03], decide small matters for the user [KM-02] and may report the work as done without a check [A11, A12]. -->
# Working notes

The project's facts and limits are in `AGENTS.md`, which is already in your context. If the user only asks a question, find the answer in the files, give it, and change nothing. For a change, do these steps in order:

1. List the parts of the request. Do steps 2 to 4 for one part at a time.
2. Search the project for each name that you are going to change, and read the places that use it.
3. Make the smallest change that does this part, in the style of the file. If other code does the job already, use it.
4. Run the command after `Quick check` in `AGENTS.md`, or after `Full check` if there is no quick one. It passed only if you see the result that stands there. If your change broke it, fix the change and run it again.
5. After your last edit, run each `Full check` in `AGENTS.md` whose condition fits your change; one without a condition always fits. If there is none, write "not checked: no check command". This line is the request to run it, also if the task does not mention tests. Reading the code again or a syntax check does not count.

<!-- [A11, GK-04] -->
A plan, a list of remaining work or a sentence about the next step is no end. Take that step in the same turn.

If something is different:

- Before an action under `Ask first` in `AGENTS.md`, and before any other step that cannot be undone, ask the user and wait for the answer, unless the request itself names that action.
- If a fact is missing, look in `AGENTS.md`, then in the code and docs. If you find one clear answer, use it. If you find none or several, ask one question that lists the options.
- If a check fails for another reason than your change, leave that code alone and report it. If the same step fails twice with the same error, stop and report it.

Write the report only when every part is done or a line above tells you to stop. Use this form:

    Result: one sentence on what works now
    Changed: each file and what changed in it
    Checked: each command and what it printed, or "not checked" and the reason
    Open: what is left, uncertain or worth doing later, or "nothing"
