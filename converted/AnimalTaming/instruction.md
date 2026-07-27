# Animal Taming Trainer

Automatically tames nearby animals to train the **Animal Taming** skill up to its cap (GM).

Converted from the Razor Enhanced script by TheWarDoctor95 (originally a uosteam script by Aga)
to the Legion Scripting (TazUO) Python API.

## What it does

1. Reads your current Animal Taming skill; stops immediately if it's already at cap.
2. Continuously scans for the nearest tameable animal within 12 tiles.
3. Walks/pathfinds to the animal (if `enableFollowAnimal` is on).
4. Uses Animal Taming on it, then watches the journal to figure out the result
   (success, failure, too far, no chance, etc.).
5. On a successful tame it:
   - Renames the pet to `renameTamedAnimalsTo`.
   - Releases it if you're over your follower cap (`numberOfFollowersToKeep`).
   - Adds it to the ignore list so it isn't re-tamed.
6. Optionally auto-heals you (bandages or Magery) and optionally uses Peacemaking
   to calm aggressive creatures.

## How to use

1. Copy the `AnimalTaming` folder (or just `AnimalTaming.py`) into your Legion/TazUO
   scripts directory.
2. Open `AnimalTaming.py` and edit the options at the top (see below).
3. Run the script from in-game. Stand near tameable animals (a stable / farm / spawn
   area works well).
4. To stop, stop the script in-game (the loop honors the stop request).

## Options (top of the script)

| Option | Meaning |
| --- | --- |
| `renameTamedAnimalsTo` | Name applied to every animal you successfully tame. |
| `petsToIgnore` | List of names to never target (your own pets, guildmates', etc.). |
| `numberOfFollowersToKeep` | Auto-release the freshly tamed animal if your follower count exceeds this. |
| `maximumTameAttempts` | Max attempts on a single animal before ignoring it. `0` = try forever. |
| `minimumTamingDifficulty` | Only target animals whose taming difficulty is at least this. |
| `healUsing` | `'Healing'` (bandages), `'Magery'` (Heal/Greater Heal), or `'None'`. |
| `enablePeacemaking` | `True`/`False` — use Peacemaking to calm aggressive mobs. |
| `enableFollowAnimal` | `True`/`False` — pathfind toward the animal being tamed. |
| `journalEntryDelayMilliseconds` / `targetClearDelayMilliseconds` | Timing tweaks for higher-latency shards. |
| `releaseContextEntry` / `releaseConfirmGumpId` / `releaseConfirmButton` | Pet-release context/gump values (shard-specific). |

## Tameable animal list

Because Legion has no built-in taming-difficulty database (Razor Enhanced provided one via
`Scripts.glossary.tameables`), the script embeds a `TAMEABLES` table mapping each animal's
body graphic to a taming difficulty. `minimumTamingDifficulty` filters against that table.

If the script isn't finding an animal you expect, add or adjust its body graphic and
difficulty in the `TAMEABLES` dictionary near the top of the script.
