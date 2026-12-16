# Pattern catalog
| Pattern | Use when | Key safeguard / test |
|---|---|---|
| Request/reply | Caller needs immediate outcome | Bounded timeouts; contract error cases |
| Publish/subscribe | Multiple consumers need independent updates | Replay, dedupe and consumer isolation |
| Content-based router | Processing differs by validated type | Unknown route goes to controlled error |
| Message translator | Systems have different schemas | Golden input/output and invalid type tests |
| Canonical data model | Multiple systems share stable domain semantics | Version model; preserve required fields |
| Splitter/aggregator | Parts are processed independently | Bound count, order, timeout and memory |
| Dead-letter channel | Failed messages need investigation | Redact payload; controlled replay and expiry |
| Idempotent consumer | Deliveries can repeat | Durable atomic dedupe and concurrency test |
| Transactional outbox | DB state and publication must converge | Failure between commit and publish; replay |
| Saga | Distributed operations cannot share one transaction | Compensations, idempotency and escalation |
