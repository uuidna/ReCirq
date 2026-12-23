import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "ReCirq";

const SRC = fileURLToPath(new URL(".", import.meta.url));

export interface QaoaMaxcut {
  repository: string;
  graph: string;
  nodes: number;
  edges: number;
  p: number;
  gamma: number;
  beta: number;
  expectedCut: number;
  randomCut: number;
  maxCut: number;
  approximationRatio: number;
  cirq: string;
}

export interface XebCollision {
  repository: string;
  qubits: number;
  depth: number;
  seed: number;
  dimension: number;
  collision: number;
  porterThomas: number;
  uniform: number;
  ratio: number;
  cirq: string;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  experiments: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "recirq_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function qaoaMaxcut(nodes = 4): QaoaMaxcut {
  return runPython<QaoaMaxcut>(["qaoa_maxcut", String(nodes)]);
}

export function xebCollision(qubits = 4, depth = 12): XebCollision {
  return runPython<XebCollision>(["xeb_collision", String(qubits), String(depth)]);
}
