# Session 2, Your Task, and the First Python

Four hours. The first code of the module. Python runs in Google Colab, in the
browser, so nothing is installed and no machine is set up in advance.

## Objectives

- Explain why a program does what it says and not what was meant
- State a task as records and three actions that can be checked
- Build a decision table that covers every case of one rule
- Run a Python program that repeats a step once for every item of a list
- Read an error message and name the line the computer refused

## Activities

- Opening game: one instruction at a time, taken literally
- Tasks from home written on a digital card, three read out, one checked
- A decision table for one rule, with a neighbour hunting the missing row
- First Python session: the ice block typed by hand, run and changed
- Handed in: a Task Card, a table, a notebook that runs, and one error

## Running order

| Minutes | Block |
|---|---|
| 15 | Opening logic game: the literal machine |
| 15 | The course space and the material, checked on every laptop |
| 20 | The task on a digital card: why, spares, too big, the cafe example, the teacher's example card |
| 40 | The Task Card written on the laptop and handed in, three read out, the neighbour's check in comments |
| 45 | The rule that forgot a case, then the decision table |
| 10 | Break |
| 10 | Notebook and Colab, opened |
| 15 | Warm up on the numbers of the ice: calculator, types, break it on purpose |
| 25 | The eight lines piece by piece, which names a variable can have, four things live |
| 25 | Type it, run it, three changes, read an error |
| 20 | Checked off, the three questions, what to bring |

## The opening game

Every session opens with a logic game, ten to fifteen minutes, no laptops, before
any content. It wakes the room up and it shows how a machine reasons, which is the
step without which none of the rest lands.

This session's game is the literal machine. One person holds a card with a simple
drawing on it and describes it out loud. A second person draws it on the board,
doing exactly what the words say and nothing more: no questions, no filling in the
gaps, no help from the room. Round two uses a new drawing, a new pair, and only
five instructions: pen down, pen up, line of N steps, turn left, turn right.

The debrief is one sentence. A machine does what the instruction says, and never
what the instruction meant. Nobody drew the wrong thing on purpose, the instruction
left something out, and the board is the proof. Two blocks later the same gap gets
written down properly, as the row a rule forgot.

## The idea the session turns on

A problem is what a learner brings. One page doing one task is what gets built.
The page does not fix the whole situation, it does the one job currently done by
hand, the same way every time. Everything else follows from stating that job
precisely enough to test it.

## The notebook

`ice-block.ipynb` opens with a warm up on the same numbers: Python as a calculator
(`+ - * / // **`), the three types `int`, `float` and `str`, two small problems and
three cells that refuse to run on purpose. Then it takes the ice block argued about
in session 1 and runs it:

A Jupyter notebook is a document made of cells, some with text and some with code
that runs one cell at a time. Google Colab opens it in the browser and runs the
Python, with nothing to install.

```python
ice = 100
water = 900
minutes = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for minute in minutes:
    ice = ice - 10
    water = water + 10
    total = water + ice
    print(minute, ice, water, total)
```

The first loop of the module is a `for` loop over a list, because it has no
condition to get wrong. Every piece is explained on its own: a variable, storing
again from the right, a list, the `for` loop, indentation, `print`, and `total` as
one more variable. A short section follows on which names a variable can have,
comments after `#`, and a line that runs but gives the wrong number. Four
columns come back: the minute, the ice left, the water, and the total. The last
column never moves, which is the answer the room reached on paper the week before.

Then three changes, each in its own cell: start from 95 and explain why the ice
goes below zero (the loop never looks at the ice), shorten the list and predict
the last row, and break the program on purpose and read the message. The `while`
loop, which stops on a question, comes in session 3.

## Note on pasting

Copying the eight lines is not allowed in the room. Typed code fails a few times
first, and each failure teaches one rule of the language at the only moment it is
memorable.

## Files

- `ice-block.ipynb` [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MarcoAnteghini/programming-and-software-development-basics/blob/main/02-your-task-and-the-first-python/ice-block.ipynb)
  Open it, then `File` &rarr; `Save a copy in Drive`, or nothing is saved.
- The warm up and the names section take their ideas from *Think Python*, 3rd edition,
  chapters 1 and 2, by Allen B. Downey, rewritten on the numbers of the ice block.
- `slides.html`, self-contained
- `slides.pdf`
- Templates in [`../templates`](../templates): the Task Card and a filled example card
