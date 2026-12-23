import test from "node:test";
import assert from "node:assert/strict";
import { qaoaMaxcut, quantumlibMetadata, REPOSITORY, xebCollision } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream Cirq`, () => {
  assert.equal(quantumlibMetadata().package, "cirq");
  const qaoa = qaoaMaxcut(4);
  assert.ok(qaoa.expectedCut > qaoa.randomCut);
  const xeb = xebCollision(4, 12);
  assert.equal(xeb.dimension, 16);
  assert.ok(Math.abs(xeb.collision / xeb.porterThomas - 1) < 0.25);
  assert.throws(() => qaoaMaxcut(2), /at least 3/);
});
