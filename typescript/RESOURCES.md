# TypeScript Resources

## Knowledge

- [TypeScript Handbook: The Basics](https://www.typescriptlang.org/docs/handbook/2/basic-types.html)
  Static type checking, what `tsc` emits, "erased types", and the `strict` flags. Use for: lesson 0001, and any question about what the checker does and doesn't do at runtime.
- [TypeScript in 5 minutes](https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html)
  TypeScript as JavaScript plus a type system; inference; a first `interface`. Use for: a quick reminder of the big picture.
- [TypeScript Handbook: Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html)
  Primitives, arrays, `any`, annotations and inference, union types, optional properties, type aliases vs interfaces. Use for: lessons 0002 and 0005.
- [TypeScript Handbook: Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
  Type guards and the strings `typeof` returns. Use for: making a union or `unknown` usable (lesson 0002).
- [TypeScript Handbook: More on Functions](https://www.typescriptlang.org/docs/handbook/2/functions.html)
  Function type expressions, optional and default parameters, `void`, rest parameters, `unknown`. Use for: lessons 0002 to 0004.
- [TypeScript Handbook: Object Types](https://www.typescriptlang.org/docs/handbook/2/objects.html)
  Optional and `readonly` properties, and `extends`. Use for: lesson 0005. (It replaces the old `handbook/interfaces.html` page, now marked deprecated.)
- [TSConfig reference: `strict`](https://www.typescriptlang.org/tsconfig/strict.html)
  What `"strict": true` in this course's `tsconfig.json` switches on. Use for: when a check surprises you.
- [Node.js docs: Modules: TypeScript](https://nodejs.org/api/typescript.html)
  Node's built-in type stripping: stable since v25.2.0, runs erasable syntax only, "no type checking is performed", and type imports need `import type`. Use for: lessons 0001 and 0006, and choosing between `node` and `ts-node`.
- [ts-node docs](https://typestrong.org/ts-node/docs/) and [ts-node options](https://typestrong.org/ts-node/docs/options/)
  The "TypeScript execution engine and REPL for Node.js" these labs use; type checking is on by default (`typeCheck` defaults to `true`). Use for: lesson 0001 and ts-node errors.
- [MDN: Loops and iteration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration)
  `for`, `while`, `for...of` and how `for...in` differs. Use for: lesson 0004.
- [MDN: Array.prototype.reduce()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce)
  The accumulator, `initialValue`, and the `TypeError` on an empty array without one. Use for: lesson 0004.
- [MDN: Spread syntax](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax)
  Spread "expands", rest "condenses". Use for: lesson 0004.
- [MDN: Nullish coalescing (`??`)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing)
  The default only for `null` or `undefined`, unlike `||`. Use for: lesson 0005.
- [Express 5 API: Application](https://expressjs.com/en/5x/api/application/), [Request](https://expressjs.com/en/5x/api/request/), [Response](https://expressjs.com/en/5x/api/response/)
  `app.get`, `app.listen` (errors such as `EADDRINUSE` go to the callback), `req.params`, `res.send`, `res.json`. Use for: lesson 0006.
- [Express: Migrating to Express 5](https://expressjs.com/en/guide/migrating-5.html)
  What changed from Express 4, including `app.listen` errors. Use for: reading older Express examples.
- [OWASP Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
  Why untrusted text must be HTML-encoded before it goes into a page. Use for: lesson 0006's `/greet/:name` challenge.
- Your own code: the six labs in this folder, each with its README.

## Wisdom (Communities)

- [TypeScript Community Discord](https://discord.gg/typescript)
  Linked from the official [community page](https://www.typescriptlang.org/community). Use for: "why does the checker say this?" questions, with a Playground link.
- [Stack Overflow: `typescript` tag](https://stackoverflow.com/questions/tagged/typescript)
  Search first; most error messages have been asked about. Use for: specific compiler errors.
- [TypeScript Playground](https://www.typescriptlang.org/play)
  Not a community, but the way to share a minimal example with one.

## Gaps

- No primary source yet on structuring a small Node.js TypeScript project into modules (`import`/`export`, `tsconfig` `module` settings). Find one before a modules lesson.
- ts-node's docs don't say how actively it's maintained. npm shows 10.9.2 as the latest version. Check before recommending it over Node's built-in type stripping.
