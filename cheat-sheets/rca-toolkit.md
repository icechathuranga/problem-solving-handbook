# Cheat Sheet — The Root-Cause Toolkit

Which tool to reach for, and when. Most problems want two or three, used together.

| Tool | What it does | Best when… | Watch out for… |
|---|---|---|---|
| **5 Whys** | Drills *deep* down one cause | A single, fairly clear chain | Becoming "5 opinions"; stopping at a person; one-cause assumption |
| **Fishbone** | Spreads *wide* across categories | Many possible causes; a group | It proves nothing — still verify |
| **Pareto** | Ranks causes by size | You have counts and must prioritise | Count vs cost can rank differently |
| **Is / Is-Not** | Eliminates causes by contrast | Narrowing a fuzzy problem | Leaving the "is-not" column blank |
| **Fault tree** | Lays out failure logic (AND/OR) | Bigger / safety failures | Overkill for small problems |
| **Stratification** | Splits data into groups | An average hides the pattern | Too-small groups → noise |

## A reliable combination

1. **Is/Is-Not** — narrow where to look; kill impossible causes.
2. **Fishbone** — list every suspect across all categories (wide).
3. **5 Whys** — drill the strongest branch to its root (deep).
4. **Pareto** — confirm which causes actually carry the problem.
5. **Verify** — data or a turn-it-off test — before fixing anything.

**Golden rule:** these tools generate *hypotheses*. None proves a cause. Proof comes from data, or from
changing the cause and watching the effect move. Don't leave Diagnose until you can say:
*"the cause is ___, and here's how I know ___."*
