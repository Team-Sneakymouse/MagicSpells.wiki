# Performance diagnostics

The fork provides bounded measurements by spell name to investigate sustained tick load. Spell behavior and configuration are unchanged. Collection is disabled by default and does not require `enable-profiling` or the legacy text debug log.

[Recorder source](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/util/performance/PerformanceRecorder.java)

## Commands

```text
/ms perf start 60
/ms perf status
/ms perf stop
```

`start` defaults to 60 seconds and accepts 1–300 seconds. It refuses to replace an active capture. `stop` finishes early and queues the report. Collection expires against a monotonic wall clock; the next server tick writes the report. An in-flight operation can finish after the deadline, so elapsed time may exceed the requested duration. Reload/unload stops an active capture and writes its partial report.

All commands require `magicspells.command.profilereport`, the existing operator permission used by `/ms profilereport`. The console log announces the completed JSON path under `plugins/MagicSpells/performance/`. Files are unique and remain until removed manually. The `stop` command's queued message does not mean the file has finished writing; check for `[MS-PERF] Saved` or a write error in the log.

## Measurements

| Operation | Key | Included work |
| --- | --- | --- |
| `passive_ticker` | Passive spell and interval | Copying/iterating registered entities and dispatching activation |
| `passive` | Passive spell | Actual activation, including delayed activations and failed/cancelled attempts |
| `reagents` | Spell and configured/event reagent source | Reagent checks through `hasReagents` |
| `inventory_scan` | Nearest measured parent spell | Inventory counting, with slot count and matching-call count |
| `item_tag` | ItemTagSpell name and inventory type | Inventory tagging, with slots, examined items, mapping count and item updates |

Rows contain calls, total inclusive nanoseconds, self nanoseconds, maximum call duration, and counters. Self time subtracts measured child scopes only; it includes uninstrumented child work and some collection overhead. This is wall time on the capture thread, not CPU time. Async work is excluded. Recursive calls contribute to inclusive totals at each nesting level, so do not sum inclusive rows as a tick budget.

`REGISTERED_ENTITIES` and `MAPPING_COUNT` are sums across calls; divide by calls for their average. `ACTIVATIONS` counts attempts rather than successes. `MATCH_CALLS` counts the three-argument `MagicItems.matches` entry once, attributed to the innermost active scope. Matching outside an active scope is reported as `unattributedMatchCalls`. No timer runs around each individual comparison. Inventory-scan duration includes matching plus inventory access and iteration.

Reports include capture timestamps, actual elapsed time, server ticks, server/plugin versions, and start/end rolling average MSPT. They do not include player identities or inventory contents.

## Using a report

1. Capture 60 seconds during the TPS problem with representative player locations and activity.
2. Sort `passive_ticker` and `passive` rows by `totalNanos` to identify expensive spell names. Do not add ticker and activation totals together.
3. Follow the same spell name into `reagents` and `inventory_scan`. High `MATCH_CALLS` with high total scan time identifies repeated matching work.
4. Inspect `item_tag` for `oldItemFixer`. Compare matching attempts with actual updates to quantify repeated migration scans.
5. Change one variable and repeat under comparable load. Verify the overall MSPT improvement separately with Spark.

At most 4,096 distinct operation/spell/detail keys are retained. Further new keys increment `droppedScopes`. A report with drops has incomplete attribution. Scope timing and counters have overhead while enabled, so compare instrumented captures with each other and also take a baseline without collection. Disabled scope entry allocates no scope and reads no clock; normal spell calls still pass through small wrappers.
