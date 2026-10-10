# Performance diagnostics

The fork provides bounded server-thread measurements by configured spell name. Collection is disabled by default and independent of `enable-profiling` and debug logging. It measures shared execution paths, not every Java method or all server work.

[Execution source](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/util/performance/PerformanceExecution.java)

## Commands

```text
/ms perf start 60
/ms perf status
/ms perf stop
```

`start` defaults to 60 seconds and accepts 1–300 seconds. It refuses to replace an active capture. All commands require `magicspells.command.profilereport`.

`stop` finishes early and queues a JSON report under `plugins/MagicSpells/performance/`. The player or console that started the capture receives `[MS-PERF] Saved` and the path after writing succeeds, or a failure message if writing fails. Detailed write errors also go to the console. The recipient remains the capture initiator even if another operator stops it. A queued message does not mean writing has finished. Files remain until removed manually.

Tab completion suggests `start`, `stop`, and `status`. After `start`, it suggests `15`, `30`, `60`, `120`, and `300` seconds; any integer from 1 through 300 is accepted. With no action, `/ms perf` shows the current status.

Collection expires against a monotonic wall clock; a subsequent server tick stops the capture and queues its export. In-flight operations may finish after the deadline. Reload/unload writes an active capture and drains queued exports, waiting for any write already in progress.

## Measurements

Reports group measurements by operation, spell owner, and operation detail:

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

Reports include timestamps, elapsed time, server ticks, server/plugin versions, and start/end rolling average MSPT. They contain no player identities or inventory contents. Runnable class labels, especially lambda names, may change between builds; compare spell and operation totals first.

## Coverage limits

- Direct calls to overridable `castSpell`, `castAtEntity`, or `castAtLocation` can bypass dispatch scopes. This includes some targeted administrative command paths. An enclosing event/task may still measure them without identifying the invoked spell.
- Direct Bukkit scheduling/registration, `BukkitRunnable`, external libraries, and external plugin execution do not automatically receive these hooks.
- Shared manager work may have no spell owner. Unknown ownership appears as `[unattributed]`; ownership follows execution/registration, not necessarily the ultimate source of load.
- Delayed subspells receive their own identity when executed. There is no retained causal call tree linking separate ticks.
- This is not vanilla entity tracking, packet processing, or a complete plugin/server tick budget. A quiet report is not proof that MagicSpells is inexpensive.

## Using a report

1. Capture representative activity. Group self time by spell to find measured cost without adding nested inclusive totals twice.
2. Inspect `task`, `event`, and `passive` rows. Passive ticker task details include `TicksListener$Ticker` and the interval.
3. Inspect `reagents` and `inventory_scan` for expensive spells. Compare scan duration, matching counts, and invocation volume.
4. For migration scans, inspect MagicSpells item-updater event rows (`PersistentDataUpdater` / `ChunkMagicItemListener`) rather than a per-spell inventory-open handler — [[ItemTagSpell]] registers mappings into that shared tag-then-update path. Capture ordinary chests, spell menus, and vault interfaces separately under controlled actions; reports do not classify inventory sources.
5. Repeat a matched test after changing one variable. Verify overall MSPT and stack-level costs separately with Spark.

At most 4,096 operation/spell/detail keys are retained. Further new keys increment `droppedScopes`; their counters are discarded rather than assigned to another spell. Reports with drops have incomplete timing and attribution.

Disabled measurement reads no clock and allocates no recording scope. Ownership uses thread-local frames allocated on first use of each nesting depth and reused afterwards. Scheduling allocates a wrapper and metadata per registration, even while idle. Enabled recording adds clock reads, aggregation, and allocations. Compare captures with each other and also collect an uninstrumented baseline.

The legacy `/ms profilereport` remains unchanged for compatibility. Avoid enabling both profilers when measuring overhead.
