# Working on Jihoop GUI

Read the [README](README.md), check `git status` and preserve local edits.

- Keep a live window at a stable address on one thread. Its images, fonts,
  atlas and display connection share its lifetime.
- Route actions by stable widget IDs. Draw IME preedit temporarily and apply
  each commit exactly once. Use private displays for automated input.
- Keep [assets](assets/) and their license together at the selected revision.

Fetch missing dependencies with `jihoop fetch --locked`. For focus changes,
run `jihoop test --offline unit/focus layout/ids` without a display.
Leave full suites to CI. Push only when authorized. Monitor CI only on request.

Use the relevant section of [AGENTS-full.md](AGENTS-full.md) for
[widgets and input](AGENTS-full.md#widgets-and-input),
[rendering and assets](AGENTS-full.md#rendering-and-assets),
[focused checks](AGENTS-full.md#focused-checks),
[shared tools](AGENTS-full.md#shared-tools)
or [tests and CI](AGENTS-full.md#tests-and-ci).
