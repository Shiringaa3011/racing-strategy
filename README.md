# Racing Strategy

> Data-driven Formula 1 race strategy optimizer: a stochastic race simulator built from public timing data, searched for the best pit-stop and tyre plan.

![status](https://img.shields.io/badge/status-early%20development-orange)
![python](https://img.shields.io/badge/python-3.14-blue)
![license](https://img.shields.io/badge/license-Apache--2.0-green)

<!-- TODO: add demo GIF / dashboard screenshot here -->

## Goal

Recommend an **optimal** race strategy rather than imitate what teams did:

1. **Pre-race plan** — from practice, qualifying and sprint data, produce a baseline strategy (stops, compounds, pit windows) plus fallback plans, with a distribution of finishing outcomes.
2. **In-race decisions** — from live timing updates, decide whether to pit now and onto which compound.

## Approach

Strategy is found by searching over plans in a **race simulator** whose components are learned from data:

| Component | Predicts |
|---|---|
| Pace & tyre degradation | lap time by compound, tyre age, fuel, track temperature |
| Pit loss | time lost in the pit lane, green vs SC/VSC |
| SC / VSC / red flag hazard | probability of neutralisations per lap |
| Overtaking & traffic | chance to pass, dirty-air time loss |
| Rival strategy | when and onto what rivals will pit |
| Regulations | hard constraints (two compounds, stint limits, tyre sets) |

Monte Carlo rollouts estimate the outcome distribution of each candidate plan.
Design details: [`docs/spec.md`](docs/spec.md) · decisions log: [`docs/decisions.md`](docs/decisions.md).

## Roadmap

- [ ] **0. Project skeleton** — tooling, CI, spec
- [ ] **1. Data pipeline** — raw JSON → `laps`, `stints`, `pit_stops`, `track_status`
- [ ] **2. Reference data** — tracks, pit loss, tyre rules, regulations
- [ ] **3. MVP** — degradation model + deterministic single-car simulator + DP optimal plan
- [ ] **4. Stochastic simulation** — SC/VSC model, Monte Carlo, Bayesian degradation
- [ ] **5. Full field** — rivals, overtaking, traffic, simulator calibration
- [ ] **6. Evaluation** — rolling backtest on 2026, natural experiments, case studies
- [ ] **7. In-race decisions** — race replay engine, per-lap / per-sector re-planning
- [ ] **8. Packaging** — dashboard demo, API, Docker

## Quick start

Requires [uv](https://docs.astral.sh/uv/) and Linux / WSL.

```bash
git clone https://github.com/Shiringaa3011/racing-strategy.git
cd racing-strategy
uv sync                 # creates .venv with Python 3.14 and dev tools
uv run pytest
```

<!-- TODO: data download & usage commands once stage 1 lands -->

## Project structure

```
src/racing_strategy/   # package: data, features, models, sim, strategy, eval
notebooks/             # exploration & analysis
configs/               # YAML configs for data, models, simulator
data/                  # local data (not tracked, except data/reference)
docs/                  # spec, decisions, model card
tests/
```

## Data & attribution

Built on public data from:

- [TracingInsights](https://github.com/TracingInsights) — F1 telemetry and timing archives (Apache-2.0)
- [FastF1](https://github.com/theOehrly/Fast-F1)
- [OpenF1](https://openf1.org)
- [Jolpica-F1](https://github.com/jolpica/jolpica-f1) (Ergast successor)

## License

Code is licensed under [Apache-2.0](LICENSE). Third-party data keeps its original license.

---

*This is an unofficial project and is not associated in any way with the Formula 1 companies. F1, FORMULA ONE, FORMULA 1 and related marks are trade marks of Formula One Licensing B.V.*
