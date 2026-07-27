# Conversion notes / uncertainties

Things that could not be converted 1:1 or that may need per-shard tuning.

## 1. Tameable list & taming difficulty (biggest gap)
The original used Razor Enhanced's `Scripts.glossary.tameables.GetAnimalIDsAtOrOverTamingDifficulty()`
which is backed by a full database of body graphics and their taming difficulties. Legion/TazUO
has no equivalent, so:

- A curated `TAMEABLES` dictionary (body graphic → difficulty) is embedded in the script.
- The difficulties are approximate OSI values and the list is **not exhaustive** — it covers
  common tameables. You may need to add graphics/difficulties for your shard's creatures.
- A few entries (e.g. forest ostard vs. desert ostard body ids, "slime"/misc entries) are
  best-guesses and flagged in comments.

## 2. Following the animal
The original manually walked the player tile-by-tile using `Player.Walk` plus a hand-rolled
"stuck" detector. This was rewritten to use Legion's `API.PathfindEntity`, which is more robust.

- If pathfinding can't reach the animal within `catchUpToAnimalTimerMilliseconds`, the script
  reports **"Player stuck!"** and stops, mirroring the original behavior.
- `Player.Direction`-based un-sticking logic from the original was dropped in favor of
  pathfinding. Behavior around complex obstacles may differ slightly.

## 3. Timers
Razor's `Timer.Create` / `Timer.Check` were re-implemented in pure Python (`timer_create` /
`timer_check`) using `time.time()`. Semantics preserved: a timer "checks true" while running
and "false" once expired. Creating a timer with `1` ms means it is immediately ready.

## 4. Journal checks
- `Journal.SearchByName(text, name)` (which also matched the speaker's name) was converted to
  `API.InJournal(text)`, which only matches the message text. In practice the taming messages
  are unique enough that this is fine, but a nearby player/creature emitting the same text
  could theoretically be matched.
- `Journal.SearchByType(..., 'Regular'/'System')` message-type filtering isn't available in
  Legion; only the text is matched.

## 5. Pet release (over follower cap)
The original did:
```
Misc.WaitForContext(serial, 2000)
Misc.ContextReply(serial, 8)
Gumps.WaitForGump(2426193729, 10000)
Gumps.SendAction(2426193729, 2)
```
This became `API.ContextMenu(serial, releaseContextEntry)` + `API.WaitForGump` + `API.ReplyGump`.

- **Uncertain:** Legion documents context-menu entries as starting at `0`, whereas Razor's
  `ContextReply` used `8`. The value is kept configurable via `releaseContextEntry` (default 8);
  if release doesn't fire, try `7`.
- The confirmation gump id (`2426193729`) and button (`2`) are shard/client specific and are
  exposed as `releaseConfirmGumpId` / `releaseConfirmButton`.

## 6. Healing
- `'Healing'` now uses `API.BandageSelf()` instead of manually finding a bandage, using it,
  and targeting self. Functionally equivalent and simpler.
- `'Magery'` uses `API.CastSpell('Heal' / 'Greater Heal')` followed by `TargetSelf()`. The
  original pulled cast delays from `Scripts.glossary.spells`; those aren't available, so fixed
  delays (1.5s Heal / 3s Greater Heal) are used. Note the original had a typo
  (`spells.spell['Heal']`) in that branch anyway.

## 7. Peacemaking / instruments
- The original found an instrument via `Scripts.glossary.items.FindInstrument`. Replaced with a
  `FindType` search over a list of common instrument graphics (`INSTRUMENT_GRAPHICS`). Add your
  instrument's graphic if it isn't detected.
- Enemy detection used `Scripts.glossary.enemies.GetEnemyNotorieties()`; replaced with the
  notoriety list `[Gray, Criminal, Enemy, Murderer]` via `API.NearestMobiles`.

## 8. Ghost / skill values
- `Player.IsGhost` → `API.Player.IsDead`.
- `Player.GetRealSkillValue` / `GetSkillCap` → `API.GetSkill('Animal Taming').Base` / `.Cap`
  (`.Base` is the real/trained value; `.Value` would include buffs).
