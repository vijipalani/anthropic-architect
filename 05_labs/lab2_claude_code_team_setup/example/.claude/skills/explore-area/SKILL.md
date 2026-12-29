---
name: explore-area
description: Map an unfamiliar area of the codebase and return a short summary. Use before changing code you have not seen.
context: fork
allowed-tools: Read, Grep, Glob
argument-hint: "[folder or feature name]"
---
Explore $ARGUMENTS.
1. Use Grep to find entry points, then Read to follow imports.
2. Return at most 15 lines: purpose, key files, data flow, risks.
