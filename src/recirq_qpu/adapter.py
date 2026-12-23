"""ReCirq experiments computed locally with the upstream cirq package."""

from __future__ import annotations

import itertools
from importlib.metadata import version
from typing import Any

REPOSITORY = "ReCirq"
UPSTREAM = "https://github.com/quantumlib/ReCirq"
EXPERIMENTS = ("qaoa_maxcut", "xeb_collision")
_SEED = 0


def _ring(nodes: int) -> list[tuple[int, int]]:
    return [(i, (i + 1) % nodes) for i in range(nodes)]


def _cut(bits: tuple[int, ...], edges: list[tuple[int, int]]) -> int:
    return sum(bits[a] != bits[b] for a, b in edges)


def qaoa_maxcut(nodes: int = 4) -> dict[str, Any]:
    """Depth-1 QAOA max-cut on a ring of `nodes` nodes, simulated with cirq."""
    if nodes < 3:
        raise ValueError(f"nodes must be at least 3 for a ring, got {nodes}")
    import cirq
    import numpy as np
    import sympy
    from scipy.optimize import minimize

    edges = _ring(nodes)
    qubits = cirq.LineQubit.range(nodes)
    gamma, beta = sympy.Symbol("gamma"), sympy.Symbol("beta")
    circuit = cirq.Circuit(
        cirq.H.on_each(*qubits),
        (cirq.ZZ(qubits[a], qubits[b]) ** (gamma / np.pi) for a, b in edges),
        cirq.rx(2 * beta).on_each(*qubits),
    )
    cuts = np.array([_cut(bits, edges) for bits in itertools.product((0, 1), repeat=nodes)])
    simulator = cirq.Simulator(dtype=np.complex128)

    def expected(x: np.ndarray) -> float:
        state = simulator.simulate(circuit, cirq.ParamResolver({gamma: x[0], beta: x[1]}), qubit_order=qubits).final_state_vector
        return float(np.abs(state) ** 2 @ cuts)

    grid = np.linspace(0, np.pi, 13)
    start = max(((g, b) for g in grid for b in grid), key=lambda x: expected(np.array(x)))
    best = minimize(lambda x: -expected(x), np.array(start), method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-10})
    expected_cut = -float(best.fun)
    max_cut = int(cuts.max())
    return {
        "repository": REPOSITORY,
        "graph": "ring",
        "nodes": nodes,
        "edges": len(edges),
        "p": 1,
        "gamma": float(best.x[0]),
        "beta": float(best.x[1]),
        "expectedCut": expected_cut,
        "randomCut": len(edges) / 2,
        "maxCut": max_cut,
        "approximationRatio": expected_cut / max_cut,
        "cirq": version("cirq-core"),
    }


def xeb_collision(qubits: int = 4, depth: int = 12) -> dict[str, Any]:
    """Collision probability of a random circuit's output, against Porter-Thomas 2/(D+1)."""
    if qubits < 2:
        raise ValueError(f"qubits must be at least 2, got {qubits}")
    if depth < 1:
        raise ValueError(f"depth must be at least 1, got {depth}")
    import cirq
    import numpy as np
    from cirq.experiments.random_quantum_circuit_generation import random_rotations_between_grid_interaction_layers_circuit

    line = [cirq.GridQubit(0, i) for i in range(qubits)]
    circuit = random_rotations_between_grid_interaction_layers_circuit(line, depth=depth, seed=_SEED)
    state = cirq.final_state_vector(circuit, qubit_order=line, dtype=np.complex128)
    probabilities = np.abs(state) ** 2
    dimension = 2**qubits
    collision = float(np.sum(probabilities**2))
    porter_thomas = 2 / (dimension + 1)
    return {
        "repository": REPOSITORY,
        "qubits": qubits,
        "depth": depth,
        "seed": _SEED,
        "dimension": dimension,
        "collision": collision,
        "porterThomas": porter_thomas,
        "uniform": 1 / dimension,
        "ratio": collision / porter_thomas,
        "cirq": version("cirq-core"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "cirq",
        "version": version("cirq-core"),
        "experiments": list(EXPERIMENTS),
    }
