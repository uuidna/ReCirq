"""ReCirq adapter backed by https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

from typing import Any
from .mcp_client import call_tool

REPOSITORY = "ReCirq"


def quantumlib_metadata(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantumlib", {"repository": REPOSITORY, "documentation": True}, endpoint=endpoint)


def qaoa_maxcut(nodes: int = 4, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "qaoa", "nodes": nodes}, endpoint=endpoint)


def xeb_collision(qubits: int = 4, depth: int = 12, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("algorithm", {"name": "xeb", "qubits": qubits, "depth": depth}, endpoint=endpoint)


def cirq_statements(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("statements", {"topic": "cirq"}, endpoint=endpoint)
