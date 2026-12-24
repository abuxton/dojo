# Mission: TypeScript, from a script to a small web server

> **Draft, to confirm.** An agent inferred this mission from the six labs, their READMEs and the folder's history (`git log -- typescript/`). It hasn't been agreed yet. Read it, change what's wrong, then set `"mission_status": "confirmed"` in `course.json`.

## Why
Write small TypeScript programs that run on Node.js, and let the type checker catch mistakes before the code runs: first scripts, then a little web service with routes that return HTML and JSON.

## Success looks like
- You can run a `.ts` file in one command, and say which tool checked the types and which only ran the code.
- You can read a type error from `tsc` or `ts-node` and fix the code, not silence the checker with `any`.
- You can describe your data with an `interface` or `type`, and write typed functions that take it.
- You can add a route to an Express server, return JSON from it, and handle a failed start (a port that's already in use).

## Constraints
- Node.js and npm only; every tool comes from the course's `package.json` through `npx`. Nothing installed globally.
- Short sessions: one lab, one lesson, about 15 minutes.
- The six labs stay as they are; changes go in scratch copies.

## Out of scope
- Front-end frameworks (React and friends) and bundlers.
- Publishing npm packages.
- Databases and deploying the server anywhere but your own machine.
