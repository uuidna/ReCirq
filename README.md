# ReCirq · QPU Adapter

Python modules for quantum computing applications and experiments using Cirq. Research using Cirq!

- **Upstream model**: <https://github.com/quantumlib/ReCirq>
- **Primary language**: Python
- **Computed by**: the upstream `cirq` package, locally (`qaoa_maxcut`, `xeb_collision`); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with cirq installed)
npm test              # node --test tests/adapter.test.ts
```
