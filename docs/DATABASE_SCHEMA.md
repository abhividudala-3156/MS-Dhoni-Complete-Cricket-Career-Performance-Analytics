# PostgreSQL schema

- `players`: one player dimension row.
- `formats`: Test, ODI, T20I, IPL/T20 League format labels.
- `matches`: match metadata, keyed by source match identifier.
- `batting_performance`: one player innings per match and innings number.
- `bowling_performance`: one player bowling innings per match and innings number.
- `career_statistics`: source-provided format aggregates, distinct from observed match-level data.

Foreign keys connect performance facts to players and matches; match rows connect to formats. Unique constraints and `ON CONFLICT` upserts make repeated pipeline loads idempotent.
