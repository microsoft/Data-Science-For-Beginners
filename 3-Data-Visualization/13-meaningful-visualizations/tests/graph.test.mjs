import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { createLinks } from "../solution/src/graph.mjs";

for (const project of ["starter", "solution"]) {
  test(`${project}: every letter maps to its named sender and recipient`, () => {
    const component = readFileSync(new URL(`../${project}/src/components/Nodes.vue`, import.meta.url), "utf8");
    const characters = JSON.parse(component.match(/let characters = (\[[\s\S]*?\]);/)[1].replace(/,\s*\]/, "]"));
    const letters = JSON.parse(readFileSync(new URL(`../${project}/src/assets/letters.json`, import.meta.url), "utf8"));
    const links = createLinks(characters, letters);
    assert.equal(characters.length, 15);
    assert.equal(links.length, 176);
    links.forEach((link, index) => {
      assert.equal(characters[link.sid], letters[index].from);
      assert.equal(characters[link.tid], letters[index].to);
    });
    assert.equal(characters[links[0].sid], "Cécile Volanges");
    if (project === "starter") assert.match(component, /\/\/complete this code/);
  });
}

test("unknown endpoints never inherit an index from the preceding letter", () => {
  const valid = { letter_num: 1, from: "A", to: "B" };
  for (const invalid of [{ ...valid, from: "unknown" }, { ...valid, to: "unknown" }]) {
    assert.throws(() => createLinks(["A", "B"], [valid, invalid]), /Unknown character/);
  }
});

test("duplicate names fail, while repeated letters and node zero are retained", () => {
  assert.throws(() => createLinks(["A", "A"], []), /unique/);
  const letter = { letter_num: 1, from: "A", to: "A" };
  assert.deepEqual(createLinks(["A"], [letter, letter]), [{ sid: 0, tid: 0 }, { sid: 0, tid: 0 }]);
  assert.deepEqual(createLinks(["A"], []), []);
});
