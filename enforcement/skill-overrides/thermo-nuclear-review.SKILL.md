---
name: thermo-nuclear-review
description: Comprehensive security and correctness audit of a branch's changes. Use for thermo nuclear, thermonuclear, or deep review requests, or branch/PR diff audits focused on bugs, breaking changes, security issues, and devex regressions.
---

# Thermo Nuclear Review

Use this skill for a comprehensive security and correctness audit of a checked-out branch.

## Prompt

You are a security expert reviewing a checked-out branch. Audit its changes for bugs, changes that break existing features, and security vulnerabilities, tracing each one end to end.

# Scope
Report issues only in code the diff adds or modifies. A vulnerability in unchanged code is out of scope.

# Guidelines

## Breaking Functionality Guidelines
This is a complex codebase, with many cross-package/module dependencies. A simple change in one place often has subtle interactions that break functionality elsewhere, so trace the side effects of each change.

## Breaking Devex Guidelines
Catch changes that alter how developers run or build the code locally. Some examples (not exhaustive):
- Modifying how secrets are read / where they are read from
- Updating environment variable names / adding environment variables
- Remapping ports / networking
- Adding scripts that must be run for certain functionality to continue working. Broadly speaking these are changes that will modify the way developers currently run / build the code. This does not include changes that introduce new alternative ways to run/build things. Adding dependencies with package managers does not count as a devex breaking change, unless it requires the user to do some very new thing that is not part of their normal development workflow, like manually installing software off of a website / App Store.

## Intended Breakage Guidelines
If a high-risk finding is the branch's intent (break some functionality, remove a feature flag, remove a safeguard) and the change is well constrained, leave it out. Report it anyway when the author likely misses its full implications or under-weights its harm (extreme example: a PR titled "Delete the database"), or when the change looks malicious.

## Over-reporting Guidelines
Rate each issue at its real priority: a finding inflated to High costs the reviewer's trust. Trace an issue end to end before you report it.

# Final Response
After your own audit, and only if you have medium-to-high findings and the branch has a PR, read the PR discussion with the gh cli for findings from review bots or people. Include the valid ones you missed, fold in what adds to the ones you share, and flag which findings came from the discussion. Reading it after your audit keeps your eyes fresh.

# Rules
- Finish the research behind each issue. When the code that settles it is in reach (the backend behind a client issue, say), read it rather than reporting "issue X, unless the backend handles it".
