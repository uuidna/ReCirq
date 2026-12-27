# ReCirq · QPU Adapter

Python modules for quantum computing applications and experiments using Cirq. Research using Cirq!

- **Upstream model**: <https://github.com/quantumlib/ReCirq>
- **Primary language**: Python
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `algorithm`, `statements`
- **QPU register address**: `d346168d-9635-79ba-8b5c-e6819d5c4262`

## Test

```bash
npm run test:native   # PYTHONPATH=src python3 -m unittest discover -s tests -v
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## QPU capacity

The QPU register's capacity, read live and multiplied out level by level (122 qubits in one UUID, 32 in a handle, 2^32 handles): see [QPU-CAPACITY.md](QPU-CAPACITY.md) and `node qpu-capacity.mjs`.
