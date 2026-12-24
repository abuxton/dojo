# TypeScript Dojo 🥋

A hands-on, implementation-first TypeScript curriculum. Each lab builds on the previous one — from a single `console.log` all the way to serving a web page from your laptop.

Each lab is wrapped in a lesson made with the `teach` skill: an HTML page in [`lessons/`](lessons/) with a warm-up, the lab's code, a "break it" step, a scratch-copy exercise and a quiz. Why the course exists: [MISSION.md](MISSION.md) (a draft, to confirm). Every course in the Dojo is on the [board](../index.html).

---

## Prerequisites

| Tool | Install |
|------|---------|
| **Node.js ≥ 18** | https://nodejs.org |
| **npm** | ships with Node.js |

> You do **not** need to install TypeScript globally. Every lab uses `npx` so everything is self-contained.

---

## Quick start (all labs)

```bash
cd typescript/
npm install          # install shared deps (typescript, ts-node, express)
npm run lab01        # run any lab
```

The lessons use `npm ci` instead of `npm install`: it installs exactly what `package-lock.json` lists and never rewrites it. Lesson exercises work on scratch copies in `typescript/tmp/` (git-ignored), and `npx tsc --noEmit -p .` type-checks everything:

```bash
npm ci
open lessons/0001-run-it-and-know-who-checked-it.html
```

---

## Curriculum

| Lab | Topic | Lesson | One-liner to run |
|-----|-------|--------|-----------------|
| [Lab 01](./lab01-hello-world/) | Hello World | [0001 Run it, and know who checked it](lessons/0001-run-it-and-know-who-checked-it.html) | `npx ts-node lab01-hello-world/hello.ts` |
| [Lab 02](./lab02-types-variables/) | Types & Variables | [0002 Let the compiler infer, then narrow](lessons/0002-let-the-compiler-infer.html) | `npx ts-node lab02-types-variables/types.ts` |
| [Lab 03](./lab03-functions/) | Functions | [0003 Typed functions](lessons/0003-typed-functions.html) | `npx ts-node lab03-functions/functions.ts` |
| [Lab 04](./lab04-loops-arrays/) | Loops & Arrays | [0004 Loops and array methods](lessons/0004-loops-and-array-methods.html) | `npx ts-node lab04-loops-arrays/loops.ts` |
| [Lab 05](./lab05-interfaces-objects/) | Interfaces & Objects | [0005 Describe data with interfaces](lessons/0005-describe-data-with-interfaces.html) | `npx ts-node lab05-interfaces-objects/interfaces.ts` |
| [Lab 06](./lab06-web-server/) | Web Server | [0006 Serve typed routes](lessons/0006-serve-typed-routes.html) | `npx ts-node lab06-web-server/server.ts` |

Next up: splitting the server into modules with `import`/`export`.

---

## The "one-liner" philosophy

TypeScript compiles to JavaScript which runs on Node.js. The tool `ts-node` lets you skip the compile step and run `.ts` files directly:

```bash
npx ts-node <file>.ts
```

For a web server (Lab 06), that single command starts a server you can open in your browser.

---

## The workspace

| Path | What |
|---|---|
| [`MISSION.md`](MISSION.md) | Why this course exists, and what success looks like (draft) |
| [`RESOURCES.md`](RESOURCES.md) | Trusted sources the lessons cite, and communities |
| [`lessons/`](lessons/) | One lesson per lab |
| [`reference/`](reference/) | Printable cheat sheet and glossary: [TypeScript cheat sheet](reference/typescript-basics.html) |
| [`learning-records/`](learning-records/) | What's been learned, which steers the next lesson |
| [`NOTES.md`](NOTES.md) | Teaching notes, what was run, and known issues in the labs |
| [`course.json`](course.json) | The course manifest the [board](../index.html) is built from |
| [`../common/teach/assets/`](../common/teach/assets/) | The stylesheet and quiz component shared by every course |

---

## Reference links

- [TypeScript Official Docs](https://www.typescriptlang.org/docs/)
- [TypeScript Playground](https://www.typescriptlang.org/play) — try code in the browser without installing anything
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- [Node.js Docs](https://nodejs.org/en/docs)
- [ts-node](https://typestrong.org/ts-node/)
- [Express.js](https://expressjs.com/)
