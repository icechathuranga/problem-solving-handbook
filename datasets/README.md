# Practice Datasets

Small, realistic CSVs for the exercises. Open them in any spreadsheet. All belong to the course's
running example — late customer orders — so your practice connects into one story. (Fictional data; no
real company or personal information.)

| File | What's in it | Use it for |
|---|---|---|
| `late-delivery-reasons.csv` | Each reason an order was late, with a 2-week count (187 total) | Lesson 9 — build a **Pareto chart**; find the vital few |
| `delivery-times.csv` | 51 orders: type, day & time placed, promised vs actual days, on-time Y/N, reason | Lesson 6 — **stratify**: express vs standard, morning vs afternoon, by weekday |
| `on-time-weekly.csv` | 21 weeks of on-time %, with notes marking a carrier change and the pilot | Lesson 6 — draw a **run chart**; spot the step-change and the recovery |

## Try these
1. **Stratify `delivery-times.csv`** — on-time % by `order_type`. Express looks *worse* than standard (a clue). Then split by hour: what happens after 16:00?
2. **Pareto `late-delivery-reasons.csv`** — sort descending, add a cumulative %. Which two reasons reach ~80%?
3. **Run-chart `on-time-weekly.csv`** — plot week vs on-time %. When did it drop (see the note)? When did it recover?

**Answer key:** express on-time ≈ 59% vs standard ≈ 79%; afternoon & Monday express orders miss the
cut-off; the weekly drop begins at the new-carrier week and recovers when the express-priority pilot starts.
