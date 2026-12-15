# Session 4, Records, Files, and the Loop That Stops

Seven hours, in two halves with a lunch break between them. The first full day of the
module, and the first one where the learners' own records leave the inside of the program
and live in a file. Python runs in a browser notebook, so nothing has to be installed.

## Objectives

- Hold many records in a list, and reach any one of them
- Describe one record as a dictionary with named fields
- Read records from a file, and write a result back to a file
- Write a loop that stops on a condition instead of counting items
- Read a traceback and point at the line that broke

## Activities

- Challenge, row against row: five faults in one rule, and six tests to pass
- List lab: the real records of your task, counted and filtered
- Dictionary lab: one record per line, printed by field name
- File lab: records read from a file, a result written back and reopened
- Challenge, row against row: a signup file closed off, checked on a file nobody has seen

## Running order

| Minutes | Block |
|---|---|
| 15 | Opening game, no laptops: a pile of cards and one question |
| 40 | The previous session recalled: predict first, then run |
| 40 | Challenge 1: the rule that broke |
| 10 | Break |
| 15 | Challenge 1 debrief, and how to read a traceback |
| 25 | Many records in one box |
| 55 | Lab: your records, loaded |
| 10 | Handed in before the break |
| 20 | The record that lost a field |
| 40 | Lab: the records of your app, named |
| 25 | Where a file lives, written and read back |
| 25 | The loop that stops on a condition |
| 10 | Break |
| 60 | Challenge 2: the signups, closed off |
| 10 | Challenge 2 debrief, and the edge nobody tested |
| 10 | Names that make a comment unnecessary |
| 10 | Handed in, checked off, the three questions |

420 minutes, of which 270 are hands on the keyboard, on paper or in a team.

## The opening game, and why it is the whole session

Twelve cards, one person at the front, and a question the room can only answer by giving
instructions. Each card holds a name and two numbers, and the instruction that works is
"take the second number". Then the cards are swapped for cards with one extra number in
the middle, the same instruction is given again, and it returns a different answer without
anybody being told.

That is the difference between a record read by position and a record read by name, and it
arrives an hour before the code does.

## Two challenges, one per half

One row of desks is one team, whatever its size. Every team gets the same problem, the same
starter file and the same tests. Scoring runs in this order: correctness first, then the
explanation given by a team member chosen by the teacher rather than volunteered, then speed
only to break a tie.

The first challenge is a function with five planted faults. Two of them print a message with
a line number. Three of them produce a confident, wrong answer. Six tests are given, and the
team has to make all six pass and name all five faults.

The second challenge is a signup file: how many people, how much money, how many entries from
the top of the file are needed before a threshold is reached, and a file of names written out
and read back. The third question is the one that needs a loop which stops on a condition.
Ten minutes before the end, a second data file arrives that nobody has seen. A program that
prints a number somebody counted by hand passes the first file and fails the second.

## The error that prints, and the error that does not

Both kinds appear in this session, deliberately and in that order. `IndexError` and
`KeyError` arrive with a line number and a name. A field read by position after a new field
was inserted prints `False hours` and says nothing at all. Tests exist for the second kind,
and a test here is nothing more than a call whose answer is known in advance.

## Out of the browser

The four commands of the previous session come back with a purpose: finding the file the
program has just written. They run in two places, a Linux shell and the notebook itself with
an exclamation mark in front, so a learner without a working shell is never blocked. Version
control is not part of this session.

## The notebook

[notebook.ipynb](notebook.ipynb) opens in Colab with one click and lands in a copy of its
own. It carries the two challenges, the three labs and the data file. The signup file is also
here as [signups.txt](signups.txt), and the notebook writes its own copy, so every team starts
from the same twelve lines.
