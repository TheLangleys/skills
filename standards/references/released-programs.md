# Released programs

Read this when building or reviewing a program release. The program must run on a clean install of every operating system it claims to support, with only the prerequisites named in its installation instructions.

- **Ship or document runtime dependencies.** Include what the operating system does not supply, or name it in the installation instructions. For example, link the C runtime statically when releasing a Rust program for Windows with the MSVC target.
- **Check the release artifact.** In the release build, inspect the artifact for runtime dependencies, such as the libraries an executable imports. Verify that each is supplied by the operating system, shipped with the program, or named in the installation instructions.
- **Exercise a normal operation on a clean machine.** Before the first release for an operating system and before releasing a change that could alter what the program needs there, install and run the release artifact using [clean-machine](../../clean-machine/SKILL.md#when-to-use-one). Choose an operation that exercises the program's runtime needs, such as fetching a template over HTTPS for a tool that fetches templates. Run this check even when the program passes on a CI runner.

## Enforcement

Review this evidence with the release or, when merging starts the release, with the pull request.

| Rule | Checked by |
|---|---|
| Runtime requirements visible in the artifact | A release build check that fails on unexpected dependencies, such as undeclared library imports. When the build has no such check, the reviewer inspects the artifact. |
| Operation on a clean install with documented prerequisites | The reviewer compares the clean-machine result with the installation instructions. |
