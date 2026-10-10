# ConfigData backlog

_Generated 2026-10-10 from [`spell-index.json`](spell-index.json). Regenerate: `python3 scripts/wiki/report-configdata-backlog.py`._

Use this list when deciding which spell options should gain `getConfigData*` / `ConfigDataUtil` support. Do **not** flip wiki ConfigData cells without Java changes.

## Priority composition spells

High-traffic chain building blocks (Dummy / Multi / Passive / Conjure / …).

| spell-class | wiki | options | ConfigData yes | % | Static keys (sample) |
|---|---|---:|---:|---:|---|
| `.instant.DummySpell` | [DummySpell.md](DummySpell.md) | 1 | 0 | 0.0 | `require-entity-target` |
| `.targeted.DummySpell` | [DummySpell.md](DummySpell.md) | 1 | 0 | 0.0 | `require-entity-target` |
| `.buff.DummySpell` | [DummySpell.md](DummySpell.md) | 1 | 0 | 0.0 | `require-entity-target` |
| `.MultiSpell` | [MultiSpell.md](MultiSpell.md) | 6 | 0 | 0.0 | `can-cast-by-command`, `can-cast-with-item`, `cast-random-spell-instead`, `enable-custom-spell-cast-chance`, `enable-individual-chances`, `spells` |
| `.PassiveSpell` | [Passive-Spell.md](Passive-Spell.md) | 14 | 5 | 35.7 | `can-trigger`, `cancel-default-action`, `cancel-default-action-when-cast-fails`, `cast-without-target`, `ignore-cancelled`, `require-cancelled-event`, `send-failure-messages`, `spells`, … (+1) |
| `.instant.ConjureSpell` | [ConjureSpell.md](ConjureSpell.md) | 26 | 4 | 15.4 | `add-to-bag-of-holding`, `add-to-ender-chest`, `add-to-inventory`, `auto-equip`, `calculate-drops-individually`, `delay`, `drop-if-inventory-full`, `expiration`, … (+14) |
| `.ExternalCommandSpell` | [External-Command-Spell.md](External-Command-Spell.md) | 15 | 2 | 13.3 | `block-chat-output`, `command-delay`, `command-to-block`, `do-variable-replacement`, `execute-as-target-instead`, `execute-on-console-instead`, `require-player-target`, `str-blocked-output`, … (+5) |
| `.targeted.AreaEffectSpell` | [AreaEffectSpell.md](AreaEffectSpell.md) | 13 | 5 | 38.5 | `circle-shape`, `fail-if-no-targets`, `pass-targeting`, `point-blank`, `reverse-proximity`, `spell-source-in-center`, `spells`, `use-proximity` |
| `.TargetedMultiSpell` | [TargetedMultiSpell.md](TargetedMultiSpell.md) | 7 | 1 | 14.3 | `cast-random-spell-instead`, `pass-targeting`, `point-blank`, `require-entity-target`, `spells`, `stop-on-fail` |
| `.MenuSpell` | [Menu-Spell.md](Menu-Spell.md) | 31 | 5 | 16.1 | `auto-arrange`, `bypass-normal-cast`, `delay`, `filler`, `items`, `min-rows`, `modifiers`, `next-page-item`, … (+18) |

## Other spells below 25% ConfigData (≥3 owned options)

| spell-class | wiki | options | ConfigData yes | % |
|---|---|---:|---:|---:|
| `.BowSpell` | [BowSpell.md](BowSpell.md) | 21 | 0 | 0.0 |
| `.PlayerMenuSpell` | [PlayerMenuSpell.md](PlayerMenuSpell.md) | 21 | 0 | 0.0 |
| `.command.ScrollSpell` | [Scroll-Spell.md](Scroll-Spell.md) | 21 | 0 | 0.0 |
| `.command.ImbueSpell` | [Imbue-Spell.md](Imbue-Spell.md) | 14 | 0 | 0.0 |
| `.command.TomeSpell` | [Tome-Spell.md](Tome-Spell.md) | 14 | 0 | 0.0 |
| `.command.SpellbookSpell` | [Spellbook-Spell.md](Spellbook-Spell.md) | 13 | 0 | 0.0 |
| `.targeted.ConversationSpell` | [ConversationSpell.md](ConversationSpell.md) | 10 | 0 | 0.0 |
| `.command.ForgetSpell` | [Forget-Spell.md](Forget-Spell.md) | 9 | 0 | 0.0 |
| `.targeted.LocationVariableSpell` | [LocationVariableSpell.md](LocationVariableSpell.md) | 9 | 0 | 0.0 |
| `.command.BindSpell` | [Bind-Spell.md](Bind-Spell.md) | 8 | 0 | 0.0 |
| `.command.TeachSpell` | [Teach-Spell.md](Teach-Spell.md) | 8 | 0 | 0.0 |
| `.targeted.SummonSpell` | [SummonSpell.md](SummonSpell.md) | 8 | 0 | 0.0 |
| `.command.UnbindSpell` | [Unbind-Spell.md](Unbind-Spell.md) | 7 | 0 | 0.0 |
| `.targeted.ParseSpell` | [ParseSpell.md](ParseSpell.md) | 7 | 0 | 0.0 |
| `.targeted.ZapSpell` | [Zap-Spell.md](Zap-Spell.md) | 7 | 0 | 0.0 |
| `.MagicItemMenuSpell` | [MagicItemMenuSpell.md](MagicItemMenuSpell.md) | 6 | 0 | 0.0 |
| `.command.ListSpell` | [List-Spell.md](List-Spell.md) | 6 | 0 | 0.0 |
| `.command.SublistSpell` | [Sublist-Spell.md](Sublist-Spell.md) | 6 | 0 | 0.0 |
| `.targeted.FillSpell` | [FillSpell.md](FillSpell.md) | 6 | 0 | 0.0 |
| `.buff.ext.DisguiseSpell` | [Disguise-Spell.md](Disguise-Spell.md) | 5 | 0 | 0.0 |
| `.command.HelpSpell` | [Help-Spell.md](Help-Spell.md) | 5 | 0 | 0.0 |
| `.targeted.CaptureSpell` | [Capture-Spell.md](Capture-Spell.md) | 5 | 0 | 0.0 |
| `.targeted.ResourcePackSpell` | [ResourcePackSpell.md](ResourcePackSpell.md) | 5 | 0 | 0.0 |
| `.targeted.ext.PlaceholderAPIDataSpell` | [Placeholder-API-Data-Spell.md](Placeholder-API-Data-Spell.md) | 5 | 0 | 0.0 |
| `.RandomSpell` | [RandomSpell.md](RandomSpell.md) | 4 | 0 | 0.0 |
| `.buff.ReachSpell` | [Reach-Spell.md](Reach-Spell.md) | 4 | 0 | 0.0 |
| `.instant.MarkSpell` | [MarkSpell.md](MarkSpell.md) | 4 | 0 | 0.0 |
| `.targeted.OffsetLocationSpell` | [Offset-Location-Spell.md](Offset-Location-Spell.md) | 4 | 0 | 0.0 |
| `.buff.GillsSpell` | [Gills-Spell.md](Gills-Spell.md) | 3 | 0 | 0.0 |
| `.buff.ImpactRecordSpell` | [Impact-Record-Spell.md](Impact-Record-Spell.md) | 3 | 0 | 0.0 |
| `.buff.LightwalkSpell` | [Lightwalk-Spell.md](Lightwalk-Spell.md) | 3 | 0 | 0.0 |
| `.instant.CastAtMarkSpell` | [CastAtMarkSpell.md](CastAtMarkSpell.md) | 3 | 0 | 0.0 |
| `.instant.ext.WarpSpell` | [WarpSpell.md](WarpSpell.md) | 3 | 0 | 0.0 |
| `.targeted.RegrowSpell` | [RegrowSpell.md](RegrowSpell.md) | 3 | 0 | 0.0 |
| `.buff.MinionSpell` | [Minion-Spell.md](Minion-Spell.md) | 31 | 1 | 3.2 |
| `.targeted.SilenceSpell` | [Silence-Spell.md](Silence-Spell.md) | 11 | 1 | 9.1 |
| `.instant.SteedSpell` | [Steed-Spell.md](Steed-Spell.md) | 10 | 1 | 10.0 |
| `.targeted.MaterializeSpell` | [Materialize-Spell.md](Materialize-Spell.md) | 16 | 2 | 12.5 |
| `.instant.ConjureBookSpell` | [ConjureBookSpell.md](ConjureBookSpell.md) | 8 | 1 | 12.5 |
| `.instant.RecallSpell` | [Recall-Spell.md](Recall-Spell.md) | 8 | 1 | 12.5 |
| … | 20 more | | | |

## Opening issues (optional)

Dry-run commands (priority rows with static keys only):

```bash
python3 scripts/wiki/report-configdata-backlog.py --gh-issues
```

