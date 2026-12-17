# Iterative performance improvement

Use this playbook when a task calls for repeated improvements to one measurable performance goal. Follow the project instructions and evaluate measurements with [benchmark-checklist](../SKILL.md).

1. Define the target workload, metric, desired direction, correctness requirements, and an appropriate stopping condition. Use any target provided by the user. If the target workload cannot be reproduced, report that limitation.
2. Establish a repeatable measurement and check that it captures the intended work, counts failures, and distinguishes representative scenarios. Record the baseline, environment, configuration, and relevant correctness checks. Keep measurement inputs stable across comparisons; if the harness needs a correction, document the change and re-establish the baseline.
3. Keep a concise decision record for each attempt, including the hypothesis, change, before and after results, tests, and whether the change was kept. Use a location appropriate to the project and user preferences.
4. Test one focused hypothesis at a time. Make the change, run the correctness checks, and measure under comparable conditions. Keep a change when evidence supports a useful improvement without breaking behavior. Revert an unsuccessful change only when doing so will not discard unrelated work.
5. Revisit the hypothesis or measurement if results are inconclusive. Stop when the target is met, the remaining work is not justified, or a genuine blocker prevents progress. Report remaining uncertainty rather than inventing a performance win.
6. Summarize the metric, baseline and final results, number of attempts, accepted changes, correctness checks, limitations, and decision-record location.
