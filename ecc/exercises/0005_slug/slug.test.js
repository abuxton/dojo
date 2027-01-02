import assert from "node:assert/strict";
import { test } from "node:test";
import { slug } from "./slug.js";

test("spaces become hyphens", () => {
  assert.equal(slug("Hello World"), "hello-world");
});
