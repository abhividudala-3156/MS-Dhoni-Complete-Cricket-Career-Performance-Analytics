# Data sources and coverage

## Cricket Database API
- Documentation: https://cricketdatabase.com/documentation
- Career aggregates: `GET /v1/players/{player}/stats`
- Player lookup: `GET /v1/search?q=MS%20Dhoni`
- Authentication: `Authorization: Bearer <key>` (also supports `X-API-Key`).
- Career aggregates are stored separately in `data/raw/api/career_stats.json`.
- API plans differ. The batting log may be sample/archive-restricted; any failure or plan restriction is recorded in `extraction_status.json`.

## Cricsheet
- Downloads: https://cricsheet.org/downloads/
- The extractor obtains JSON ZIP archives for Tests, ODIs, T20Is and IPL.
- Cricsheet does not claim universal historical coverage. Coverage varies by format, competition and time period; some matches are withheld.
- The project filters actual downloaded JSON files for the player name "MS Dhoni". This means the match-level dataset is a subset, not a complete career log.
- Raw archives are retained under `data/raw/cricsheet/`. The downloaded source's own metadata and file names are preserved.

## Interpretation
Never add API career totals to Cricsheet innings totals. The former are source-provided career aggregates; the latter are calculations over the downloaded subset. Charts and SQL explicitly label match-level results as available-subset results.
