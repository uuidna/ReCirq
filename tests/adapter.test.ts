import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  for (const reqTool of ["algorithm", "statements"]) assert.ok(tools.some((t) => t.name === reqTool));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal(probe.structuredContent.name, "qaoa");

  const xeb = await callQpuTool("algorithm", { name: "xeb", qubits: 4, cycles: 12 });
  assertProofReceipt(xeb);
  assert.equal(xeb.structuredContent.name, "xeb");

  const stmts = await callQpuTool("statements", { topic: "cirq" });
  assertProofReceipt(stmts);
  assert.ok((stmts.structuredContent.statements as unknown[]).length >= 1);

  await callQpuToolExpectError("statements", { topic: "nonexistent_topic_xyz" });
});
