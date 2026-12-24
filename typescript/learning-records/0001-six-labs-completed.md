# Prior knowledge: the six TypeScript labs exist and run

The folder holds six labs, written in one go in April 2026 (with help from GitHub Copilot's coding agent, then two small fixes to Lab 01). They cover running `.ts` files with `npx ts-node`, primitive types and inference, union types and `unknown`, typed functions (optional, default and rest parameters, function types), loops and array methods, interfaces and type aliases, and an Express 5 server with three routes. All six run on Node 26 (checked on the 24th of December 2026).

**Evidence:** the code in `lab01-…` to `lab06-…`, and the history in `git log -- typescript/`. Because the labs were generated with AI help, having the files is not evidence of understanding: the lessons check depth with warm-ups, "break it" steps and quizzes before building on it.

**Implications:** the lessons wrap the labs one to one rather than going beyond them. The next new ground, once these are done, is error handling and modules: splitting the server into files with `import`/`export`, and checking types with `tsc --noEmit`.
