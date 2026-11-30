"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "../examples/interactive.html"), "utf8");
const match = html.match(/<script>([\s\S]+?)<\/script>/);
assert.ok(match, "embedded script");
const sandbox = {module: {exports: {}}};
vm.runInNewContext(match[1], sandbox, {filename: "interactive.html", timeout: 1000});
const {gateFunctions, inverter, addBits, stepDff, setupCheck} = sandbox.module.exports;
assert.equal(inverter(0), 1);
assert.equal(inverter(1), 0);
const tables = {AND: "0001", OR: "0111", XOR: "0110", NAND: "1110", NOR: "1000", XNOR: "1001"};
const vectors = [[0, 0], [0, 1], [1, 0], [1, 1]];
for (const [gate, expected] of Object.entries(tables)) {
    assert.equal(vectors.map(bits => gateFunctions[gate](...bits)).join(""), expected);
}
for (const [a, b] of vectors) {
    for (const c of [0, 1]) {
        const {sum, carry} = addBits(a, b, c);
        assert.equal(2 * carry + sum, a + b + c);
    }
}
for (const [clk, d] of vectors) {
    for (const [nextClk, nextD] of vectors) {
        for (const q of [0, 1]) {
            const actual = stepDff({clk, d, q}, nextD, nextClk);
            assert.equal(actual.d, nextD);
            assert.equal(actual.clk, nextClk);
            assert.equal(actual.q, nextClk > clk ? nextD : q);
        }
    }
}
for (const period of [2, 8, 12]) {
    const result = setupCheck(period, 2, 5, 1);
    assert.equal(result.minimum, 8);
    assert.equal(result.frequency, 125);
    assert.equal(result.slack, period - 8);
}
console.log("PASS interactive models: inverter, 24 gate rows, 8 adder rows, 32 DFF transitions, 3 timing cases");
