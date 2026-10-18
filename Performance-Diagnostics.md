# Performance diagnostics

The fork provides bounded server-thread measurements by configured spell name. Collection is disabled by default and independent of `enable-profiling` and debug logging. It measures shared execution paths, not every Java method or all server work.

[Execution source](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/util/performance/PerformanceExecution.java)

## Capture through SneakyDiagnostics

The instrumented build replaces `/ms perf` with a provider registered in SneakyDiagnostics. Install the rebuilt MagicSpells and SneakyDiagnostics plugin JARs; the original `2026.10.16-b462388fcc10` release does not expose this provider. No separate API JAR is installed. MagicSpells can still run without SneakyDiagnostics; measurements remain disabled.

```text
/diagnostics plugins status
/diagnostics plugins start 60
/diagnostics plugins stop
/diagnostics all start 60
```

`plugins start` defaults to 60 seconds and accepts 1–1800 seconds. It requires `sneakydiagnostics.plugins`; `all` requires `sneakydiagnostics.all`. Both default to operators. `all` captures entities, tick timeline, scheduler and registered plugin measurements under one ID and monotonic deadline. World filters affect only the entity collector.

SneakyDiagnostics owns capture control and writes `plugins/SneakyDiagnostics/reports/<capture-id>/plugins-1.json`. Its `providers` array includes a MagicSpells entry with plugin/instrumentation versions, completion reason, coverage and measurements. It logs the report path after writing succeeds. There are no new files under `plugins/MagicSpells/performance/`; old reports remain untouched.

The provider joins captures started after it registers. Reload/unload closes its registration before clearing state, preserving measurements so far and marking that provider incomplete with `provider_unregistered`. Other providers continue. The reloaded provider participates in the next capture. Failed starts roll back, and probe errors appear explicitly in the diagnostics report.

Collection expires against the shared monotonic wall clock; new scopes are refused at the deadline even when the next tick is delayed. SneakyDiagnostics stops and writes at tick end. In-flight scopes may finish after the deadline.

## Measurements

Instrumentation version `magicspells-execution-2` records independent views of the same scopes:

| Report field | Use |
| --- | --- |
| `totals` | All admitted scope calls, inclusive/self/max wall time and counters |
| `spellTotals` | Per-loaded-spell aggregates, sorted by self time, independent of detailed-key overflow |
| `operationTotals` | Fixed operation aggregates, independent of detailed-key overflow |
| `unattributedSpellTotals` | Unowned work and owners outside the loaded-spell snapshot |
| `omittedSpellTotals` | Combined aggregates for spell rows that cannot fit in the report |
| `rows` | Optional operation/spell/detail attribution, retaining the original row layout |

These views overlap. Do not add them together. Rank spells using `spellTotals.selfNanos`; a late expensive spell remains visible even after detail capacity is exhausted. Calls and counters in all aggregate views include scopes omitted from `rows`.

Detailed rows identify these operations:

| Operation | Owner | Included work |
| --- | --- | --- |
| `spell`, empty detail | Cast spell | Cast preparation, immediate execution or delayed-cast scheduling |
| `spell`, `execute` detail | Cast spell | Execution and post-cast handling, including execution after a cast delay |
| `subspell` | Invoked subspell | Shared normal/targeted execution paths, including direct and partial modes |
| `passive` | Passive spell | Actual activation attempt, including failed/cancelled and delayed attempts |
| `event` | Registered listener's spell, when known | Entire handler, including filtering; detail names the listener class and method |
| `task` | Owner captured at scheduling | Each callback execution; detail names the runnable class and delayed/repeating interval |
| `reagents` | Checked spell | Configured/event checks through `hasReagents` |
| `inventory_scan` | Current execution owner | Inventory counting, including access, iteration, and matching |

Initialization establishes ownership for registrations and tasks created before recording starts. It is not normally part of a capture. Tasks retain ownership metadata, not a recording session. Waiting between scheduling and execution never counts as execution time.

Rows contain calls, inclusive nanoseconds, self nanoseconds, maximum call duration, and counters. Self time subtracts measured child scopes but includes uninstrumented work and some collection overhead. This is wall time on the capture thread, not CPU time. Async execution is excluded.

Do not sum inclusive rows. Casts include execution rows, events/tasks can include passive activations, and subspells can include further casts. Calls describe the named operation, not unique successful casts. Task calls count executions; passive calls count activation attempts.

`INVENTORY_SLOTS` is summed across inventory scans. `MATCH_CALLS` counts the three-argument `MagicItems.matches` entry in the innermost measured operation. Outside measured operations, calls appear in `unattributedMatchCalls`. No timer surrounds each comparison. Inventory-scan duration is a matching-cost proxy, not isolated matching time.

The capture envelope includes timestamps, the shared start tick, duration and server/plugin versions. Provider measurements include the capture ID, actual collection offsets and elapsed time from the shared monotonic origin. Rolling MSPT belongs to the other diagnostics collectors. They contain no player identities or inventory contents. Runnable class labels, especially lambda names, may change between builds; compare spell and operation totals first.

## Coverage limits

- Direct calls to overridable `castSpell`, `castAtEntity`, or `castAtLocation` can bypass dispatch scopes. This includes some targeted administrative command paths. An enclosing event/task may still measure them without identifying the invoked spell.
- Direct Bukkit scheduling/registration, `BukkitRunnable`, external libraries, and external plugin execution do not automatically receive these hooks.
- Shared manager work may have no spell owner. Unknown ownership appears as `[unattributed]`; ownership follows execution/registration, not necessarily the ultimate source of load.
- Delayed subspells receive their own identity when executed. There is no retained causal call tree linking separate ticks.
- This is not vanilla entity tracking, packet processing, or a complete plugin/server tick budget. A quiet report is not proof that MagicSpells is inexpensive.

## Using a report

1. Capture representative activity. Rank `spellTotals` by self time. Check `totalsComplete`, `spellTotalsComplete`, `operationTotalsComplete` and `detailComplete` separately; detail loss does not invalidate complete aggregate views.
2. Inspect `task`, `event`, and `passive` rows. Passive ticker task details include `TicksListener$Ticker` and the interval.
3. Inspect `reagents` and `inventory_scan` for expensive spells. Compare scan duration, matching counts, and invocation volume.
4. For migration scans, inspect MagicSpells item-updater event rows (`PersistentDataUpdater` / `ChunkMagicItemListener`) rather than a per-spell inventory-open handler — [[ItemTagSpell]] registers mappings into that shared tag-then-update path. Capture ordinary chests, spell menus, and vault interfaces separately under controlled actions; reports do not classify inventory sources.
5. Repeat a matched test after changing one variable. Verify overall MSPT and stack-level costs separately with Spark.

The old 4,096-key cap was a defensive budget with no documented workload-based sizing. It no longer controls aggregate recording. Each admitted scope always updates global, operation and spell aggregates, even when its detail key is omitted. Counters belong to the innermost scope; an omitted child never charges its counters to its parent. Self time subtracts measured children regardless of detail retention.

Aggregate memory is bounded by the actual loaded spell-name snapshot plus the fixed operation set. Names outside that snapshot share `unattributedSpellTotals` and increment `unknownOwnerScopes`; arbitrary names cannot create unbounded aggregate keys. Unknown operations share `[other]` and increment `unknownOperationScopes`. Reload refreshes the snapshot.

Detail capacity is computed from the existing SneakyDiagnostics protocol-1 allowance of 250,000 values per provider. The calculation reserves worst-case room for metadata, all operation rows, all configured spell rows and both counters before admitting detail keys. `limits.maxDetailKeys` reports the effective capacity; there is no replacement fixed key count or new configuration option. More loaded spells leave less room for detail. Existing keys continue accumulating after capacity is reached; omitted detail scopes increment `detailOverflowScopes`.

If the spell set alone exceeds the export allowance, the report keeps the highest-self-time spell rows and combines the remainder into `omittedSpellTotals`. `omittedSpellRows` exposes that loss of names. Global/operation totals remain available. `omittedDetailRows` and `omittedDetailCalls` describe export omissions; legacy `droppedScopes` is detail-overflow scopes plus omitted detail calls. Labels over the protocol's 1,024-character allowance are truncated and flagged in `truncatedLabels`, `truncatedSpellLabels` and `truncatedDetailLabels` instead of causing the whole provider report to fail.

`totalsComplete` describes admitted, naturally finished server-thread scopes, not every method or all MagicSpells work. `spellTotalsComplete` also requires no unknown owners, omitted spell rows or truncated spell labels; `operationTotalsComplete` also requires no unknown operations. `detailComplete` requires no detail overflow, omitted rows or truncated detail labels. Forced scope closure at stop is counted in `unfinishedScopesAtStop` and marks the views incomplete. The provider's outer `complete` is false if any view is incomplete; inspect the individual flags to use the reliable views.

Disabled measurement reads no clock and allocates no recording scope. Ownership uses thread-local frames allocated on first use of each nesting depth and reused afterwards. Scheduling allocates a wrapper and metadata per registration, even while idle. Enabled recording adds clock reads, aggregation, and allocations. Compare captures with each other and also collect an uninstrumented baseline.

The legacy `/ms profilereport` remains unchanged. Avoid enabling both profilers when measuring overhead.
