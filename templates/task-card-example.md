# Task Card, worked example: the meal plan for this week

Name or code word: the teacher    Version: 2

---

## Box 1. The problem

> Every Sunday evening I spend an hour deciding what to eat during the week, and by
> midweek I am eating pasta again.

## Box 2. The task

> The page shows lunch and dinner for every day of the current week, Monday to
> Sunday, taken from a list of dishes I like.

## Box 3. The records

| Record | Fields it holds |
|---|---|
| A dish | name, type (pasta, fish, meat, legumes, eggs, vegetables), lunch or dinner or both |
| A rule | a type, the least times a week, the most times a week (fish at least 2, pasta at most 3) |
| A meal | a day, lunch or dinner, one dish |
| The week | the date of its Monday (added after the neighbour's check) |

## Box 4. Three actions

| # | The action | Checkable? | The test that proves it |
|---|---|---|---|
| 1 | Show the 14 meals of the current week | yes | Opened on any day, the page shows that whole week, Monday to Sunday, 14 meals, none empty |
| 2 | Respect the rule of every type | yes | Count the types in the week: pasta 3 times or fewer, fish 2 times or more, legumes 2 times or more |
| 3 | Never the same dish twice in a row | yes | Read the 14 meals in order: no meal has the same dish as the one before it |
| 4 | Make me eat healthy | no | none. It stays on the card as a reminder of what was wanted |

## Box 5. The decision table

The rule: a dish goes into the next meal if its type is still allowed this week and
it is not the dish of the meal before.

| Type still allowed this week? | Same dish as the meal before? | Decision |
|---|---|---|
| yes | no | put it in the meal |
| yes | yes | skip it, try the next dish |
| no | no | skip it, try the next dish |
| no | yes | skip it, try the next dish |
| *no dish in the list passes* | | *the row this table forgot* |

The row the neighbour found: every dish fails, for example on Thursday when pasta
and fish are both used up. Decision: take the dish used least this week, and show
the meal in orange so it gets noticed.

---

## The neighbour's check

| Question | Answer |
|---|---|
| One record the actions need, and the card forgot | The week: "the current week" needs the date of its Monday. Added to Box 3. |
| The action that is secretly two actions | Action 1 is "find this week's Monday" plus "fill the 14 meals". Two steps, two tests. |
| The action whose test is hand waving | Action 4. Kept, marked "no", and not built. |
