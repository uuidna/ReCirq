"""JSON command line: python -m recirq_qpu metadata | qaoa_maxcut <nodes> | xeb_collision <qubits> <depth>."""

from __future__ import annotations

import json
import sys

from .adapter import qaoa_maxcut, quantumlib_metadata, xeb_collision


def main(argv: list[str]) -> int:
    try:
        if argv[:1] == ["metadata"]:
            result = quantumlib_metadata()
        elif argv[:1] == ["qaoa_maxcut"] and len(argv) == 2:
            result = qaoa_maxcut(int(argv[1]))
        elif argv[:1] == ["xeb_collision"] and len(argv) == 3:
            result = xeb_collision(int(argv[1]), int(argv[2]))
        else:
            print(json.dumps({"error": "usage: metadata | qaoa_maxcut <nodes> | xeb_collision <qubits> <depth>"}))
            return 2
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
