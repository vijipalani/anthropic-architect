# The ten rules behind most answers

Learn these first. Most questions offer four workable ideas and ask for the best one.

1. **Must never fail? Use code, not a prompt.** Money, identity and compliance need hooks or prerequisite gates. Prompts are followed most of the time, not every time.
2. **Fix the root cause.** If the coordinator split the topic badly, improving the search agent does not help.
3. **Prefer the smallest fix that works.** "Most effective first step" usually means better descriptions or criteria before classifiers, routing layers or new infrastructure.
4. **Descriptions drive tool choice.** Wrong tool chosen? Look at the tool descriptions first.
5. **Subagents know only what you tell them.** Context must be passed explicitly.
6. **Errors should carry information.** Say what failed, whether a retry helps, and what partial results exist. Never report failure as empty success.
7. **Specific beats vague.** Named criteria and examples beat "be conservative" or "be careful".
8. **Self-reported confidence and sentiment are poor signals.** Confidence becomes useful only once calibrated against labelled data.
9. **More context is not more attention.** Split into focused passes rather than buying a bigger window.
10. **Shared goes in the repository, personal goes in the home directory.**

## Reading a question
1. Read the last sentence first: "first step", "most reliable" and "lowest effort" have different answers.
2. Underline the evidence. A log or percentage usually points at the cause.
3. Ask whether the failure is one of ordering, selection, knowledge, format or scope.
4. Remove options that treat a symptom, add infrastructure too early, or use a feature that does not exist.
