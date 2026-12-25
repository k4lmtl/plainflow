const test = require("node:test");
const assert = require("node:assert");
const { toCents, shares, settle } = require("./acerto.js");

test("gabarito: Ana 300, Beto 120, Caio 0", () => {
  assert.deepStrictEqual(
    settle([{ name: "Ana", cents: 30000 }, { name: "Beto", cents: 12000 }, { name: "Caio", cents: 0 }]),
    [{ from: "Caio", to: "Ana", cents: 14000 }, { from: "Beto", to: "Ana", cents: 2000 }]);
});

test("100 por 3 fecha sem perder centavo", () => {
  assert.deepStrictEqual(shares(10000, 3), [3334, 3333, 3333]);
});

test("vírgula e ponto", () => {
  assert.deepStrictEqual(["12,5", "12.50", "1.200", "1.200,35", "R$ 300", ""].map(toCents), [1250, 1250, 120000, 120035, 30000, 0]);
});

test("ninguém deve nada quando todos pagaram igual", () => {
  assert.deepStrictEqual(settle([{ name: "Ana", cents: 500 }, { name: "Beto", cents: 500 }]), []);
});
