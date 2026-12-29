# Performance issue

Use this playbook for a specific performance problem. Follow the project instructions and use the measurement checks in [benchmark-checklist](../SKILL.md).

1. Define the user-visible problem, workload, metric, and comparison. Use the project's benchmark when appropriate or build a narrow, repeatable measurement. Capture a baseline before changing the implementation.
2. Verify that the baseline measures the intended work, counts failures, and produces correct output. Record the environment, configuration, workload, and limitations.
3. Profile or trace the relevant path when useful to identify a likely bottleneck. Investigate eliminating unnecessary work, avoiding repeated work, reducing its frequency, deferring it, or making it cheaper. Consider concurrency when it suits the workload and preserves correctness.
4. Form a specific hypothesis and make a focused change. Follow the project's normal development and review workflow.
5. Measure the changed version under comparable conditions and run relevant correctness checks. Repeat measurements when needed to distinguish a useful difference from noise. Report an inconclusive result when the evidence does not support a conclusion.
6. Report the baseline, result, units, run count, variability, observed bottleneck if known, verification, and any limitations. Open or update a PR only when authorized by the task.

For sustained optimization across several attempts, see [Hillclimb](hillclimb.md).
