# Teaching notes

- UK English. Plain, concrete language, second person.
- The six labs are the learning code: **don't edit them**. Lessons wrap them one to one, link the `.ts` file and its README, and quote short excerpts verbatim.
- "Break it" and "Your turn" steps work in a scratch copy in `typescript/tmp/` (git-ignored by the root `.gitignore`'s `tmp/` rule). It has to be inside `typescript/` so `tmp/server.ts` can find `node_modules`. Every scratch copy gets `export {};` appended: the labs are global scripts (no `import`/`export`), so without it `tsc -p .` reports `TS2451: Cannot redeclare block-scoped variable` between the lab and the copy.
- Install with `npm ci`, not `npm install`, so `package-lock.json` never changes.
- Type-check the whole course with `npx tsc --noEmit -p .`. ts-node only checks the entry file and its imports.
- Next lesson ideas (from the learning record): split the server into modules with `import`/`export`; type a `POST` body; Node's built-in type stripping with `import type`.

## What was run (24th of December 2026)

Node v26.15.1, npm 11.21.3. `npm ci` installed typescript 5.9.3, ts-node 10.9.2, express 5.2.1, @types/express 5.0.6, @types/node 22.19.17. `package-lock.json` unchanged.

| Command | Result |
|---|---|
| `npx ts-node lab01-hello-world/hello.ts` … `lab05-…/interfaces.ts` | All five run and print the output their READMEs show, except Lab 02's last line (see below). |
| `npx tsc --noEmit -p .` | Exit 0, no errors across the six labs. |
| `npx ts-node lab06-web-server/server.ts` | Starts on port 3000. `/`, `/hello`, `/labs` return HTML / JSON / JSON (`curl -i` showed `application/json; charset=utf-8`); unknown paths return 404. Server stopped afterwards. |
| A second `server.ts` while the first runs | Prints "🚀 TypeScript web server running!", then exits without listening (`EADDRINUSE` ignored). |
| `node lab01…`, `node lab02…`, `node lab05…` (type stripping) | Run. |
| `node lab06-web-server/server.ts` | `SyntaxError: Named export 'Request' not found` (type imported as a value). |
| Every "Break it" / "Your turn" step in lessons 0001–0006 | Run in `typescript/tmp/` scratch copies; the errors and output quoted in the lessons are what they printed. The lesson 0006 scratch server (escaped `/greet/:name`, listen error handled) was started, tested with `curl`, and stopped. |

Not checked: the lessons in a real editor's hover tooltips (the literal-type claim rests on the handbook, not on a screenshot of an editor).

## Known issues in the code

Not fixed, as the course rules say. Each is pointed out in the lesson named.

1. **`lab06-web-server/server.ts`: `app.listen` ignores errors.** Express 5 passes `EADDRINUSE` and friends to the callback; the callback takes no argument, so a server that failed to bind still prints "running". (Lesson 0006.)
2. **`lab06-web-server/README.md`: the `/greet/:name` challenge is an XSS (cross-site scripting) hole.** It puts `req.params.name` into HTML unescaped; `/greet/%3Cscript%3E…` returns a live `<script>` tag. (Lesson 0006.)
3. **`lab06-web-server/server.ts` doesn't run under Node's type stripping**, because `Request` and `Response` are imported as values, not with `import type`. Fine under ts-node. (Lesson 0006.)
4. **`lab02-types-variables/README.md`: expected output says `User input length: 16`;** the program prints `22` (`"some value from an API"` is 22 characters). (Lesson 0002.)
5. **`lab02-types-variables/types.ts` comment and README hover tip say a `const` string is inferred as `string`;** it's the literal type (`"London"`, `"Alice"`). (Lesson 0002.)
6. **`lab05-interfaces-objects/README.md` links the deprecated `handbook/interfaces.html`;** the replacement is `handbook/2/objects.html`. (Lesson 0005.)
7. **`lab06-web-server/README.md` links `expressjs.com/en/guide/using-typescript.html`, which returns 404.** (Lesson 0006.)
8. **READMEs say `npm install` and "Node.js ≥ 18".** Works, but `npm install` may rewrite the lock file, and since Node 22.18 / 23.6 Node can run erasable TypeScript itself. Not wrong, just older practice. (Lesson 0001.)
9. **The labs are global scripts** (no `import`/`export`). Harmless today because no two labs share a top-level name, but a copy of any lab clashes with it under `tsc -p .`. (Lesson 0001.)
10. **Minor:** Lab 06 README shows the `/hello` JSON pretty-printed; the server sends it on one line. `greetWithTitle`'s `if (title)` treats `""` as no title (fine, but worth knowing: lesson 0003).
