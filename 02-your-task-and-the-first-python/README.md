# Session 2, Your Task, and the First Python

Four hours. The first code of the module. Python runs in Google Colab, in the
browser, so nothing is installed and no machine is set up in advance.

## Objectives

- State a task as records and three actions that can be checked
- Build a decision table that covers every case of one rule
- Run a Python program that repeats a step until a condition holds
- Read an error message and name the line the computer refused

## Activities

- Tasks from home read out loud, then the Task Card written and swapped
- A decision table for one rule, with a neighbour hunting the missing row
- First Python session: the ice block typed by hand, run and changed
- Handed in: a Task Card, a table, a notebook that runs, and one error

## Running order

| Minutes | Block |
|---|---|
| 20 | The tasks they brought, grouped, pairs announced |
| 45 | Checkable or only hopeful, then the Task Card |
| 50 | The rule that forgot a case, then the decision table |
| 10 | Break |
| 25 | One line, one thing |
| 70 | Make it run, then make it break |
| 20 | Checked off, the three questions, what to bring |

## The idea the session turns on

A problem is what a learner brings. One page doing one task is what gets built.
The page does not fix the whole situation, it does the one job currently done by
hand, the same way every time. Everything else follows from stating that job
precisely enough to test it.

## The notebook

`ice-block.ipynb` takes the ice block argued about in session 1 and runs it:

```python
ice = 100
water = 900

while ice > 0:
    ice = ice - 10
    water = water + 10
    print(ice, water, ice + water)
```

Three columns come back: the ice left, the water, and the total. The third column
never moves, which is the answer the room reached on paper the week before.

Then three changes, each in its own cell: start from 95 and explain the last row,
swap `>` for `>=` and account for the extra pass, and break the program on purpose
and read the message.

## Note on pasting

Copying the six lines is not allowed in the room. Typed code fails a few times
first, and each failure teaches one rule of the language at the only moment it is
memorable.

## Files

- `ice-block.ipynb` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MarcoAnteghini/programming-and-software-development-basics/blob/main/02-your-task-and-the-first-python/ice-block.ipynb)
  Open it, then `File` &rarr; `Save a copy in Drive`, or nothing is saved.
- `slides.html`, self-contained
- `slides.pdf`
- Templates in [`../templates`](../templates)
