# Session 3, Values, Loops, and the First Function

Three and a half hours. The session opens with no laptops: the program of the
previous session is executed by hand, one pass per row, before anything new
arrives. Python still runs in Google Colab, in the browser.

## Objectives

- Pick the right type for a value, and convert it when the type is wrong
- Write one rule as if, elif and else, one branch per case
- Read a function by hand before running it
- Wrap one rule in a function with a name, parameters and a return
- Build a project folder with a clear shape, from the command line

## Activities

- Dry run: the eight lines of the previous session executed by hand, four numbers per pass
- Budget lab: a total that survives a number typed as text
- The decision table of the card, turned into one function
- A Linux shell installed, and a project folder built command by command
- Handed in: a function, a trace on paper, and the folder on the screen

## Running order

| Minutes | Block |
|---|---|
| 10 | The shell: the install started now, left running |
| 15 | Dry run: the eight lines executed by hand, no laptops |
| 5 | The task card on one page, for whoever has not got one |
| 15 | Values: the glued sum, the type error, three conversions |
| 30 | The trip, the budget lab, and the star explained after it |
| 25 | The worked example recalled, then its table as if, elif and else |
| 10 | Break, and the restart that finishes the install |
| 25 | Functions: read by hand first, then def and return |
| 30 | Lab: one rule of the card, one function |
| 10 | The terminal, and the shape of a project folder |
| 20 | Lab: build the folder of your project |
| 10 | Handed in, what to bring, then the form filled in the room |

Of the 210 minutes, 115 are hands on the keyboard or on paper. Every command in
the terminal block is typed by everybody as it appears, not watched.

The install runs in the background, which is the point of its position: the
command goes in ten minutes into the session, the download runs through three
blocks of other work, and the restart happens at the break. Started at the end
instead, it eats the hour it was meant to fill.

## The debrief comes after the lab, not before

The broken cell multiplies a number by a text, so Python repeats the text instead
of multiplying, and the total prints without any error at all. The slide before
the lab hints at it, the slide after it answers: a class told in advance that
`10 * '23'` repeats the text has nothing left to find. The debrief sits in the
last two minutes of the lab block, so the running order does not move.

The pair of mistakes is the point of the hour. `'3' + 1` refuses and names both
kinds in red. `10 * '23'` accepts and says nothing, and a wrong total that prints
quietly is harder to catch than an error.

## The worked example, recalled before it is used

The decision table of the previous session carries the whole afternoon: the
branches block, the function block and the notebook all run on it. A class three
days later does not remember it well enough to use it, so one slide puts it back
in full before any code: the situation, the rule as it was first written, and
every row of the table including the one the room found missing.

## The dry run instead of a game

Every session opens with a logic game, no laptops, before any content. In this
session the game and the recall are the same exercise: the eight lines of the
previous session are executed by hand, one line at a time, with the four values
written down at the end of every pass. The room fills pass 3 out loud, then
passes 4 to 10 alone.

The debrief is one sentence: the loop repeats once per item of the list, and it
never looks at the value it is changing. That sentence is what makes the second
kind of loop, the one that watches a condition, worth having.

## Functions, read before they run

The slide on tracing comes before the slide with `def` on it. The call is
followed by hand, value by value, in a small table: the call, what each name in
the brackets becomes, each intermediate value, and what travels back. Only then
does the syntax appear.

The same order is asked of the learners in the last lab: the function is written
on paper first, one call is traced by hand, and only then is anything typed.

## Nothing starts from a blank page

Both labs start from a situation told before any code. The budget lab is a class
trip: a form went round asking who is coming, twenty three said yes, the ticket
is ten euro a head and the bus is one price for the whole group. A form hands
back every answer as text, even the answers that look like numbers, which is
where the broken line comes from.

The budget lab starts from four lines that already run and are already wrong:
the number of people is text rather than a number, so the multiplication
silently produces nonsense instead of failing. The fix is one of `int`, `float`
or `str`, and it is not on the last line.

The function lab starts from a decision table each learner wrote in the previous
session, so the specification exists before the code. The folder lab starts from
a shape given on the slide, not from a naming decision made under time.

## Out of the browser

The last half hour leaves Colab for a terminal. On Windows machines a Linux
shell is installed first, so that one set of commands works for the whole room
whatever the laptops are.

Four commands are enough for the day: `pwd`, `ls`, `cd`, `mkdir`. They build one
folder with a fixed shape, `README.md` beside `data/`, `docs/` and `src/`, which
is what a reader, a tool and a public repository all expect to find. Names are
lowercase, English, and have no spaces, and the reason is shown rather than
asserted: a space separates two arguments, so `cd my project` fails in front of
the room.

No version control today: the commits need a session with more hours. The folder
built here is the one that goes online later in the module, which is why the
names are fixed now.

## Files

- `slides.html`, the deck, one file, no dependencies
- `slides.pdf`, the same deck for printing or reading offline
- `notebook.ipynb`, the notebook of the session, with nothing solved

## The notebook

[Open it in Colab](https://colab.research.google.com/github/MarcoAnteghini/programming-and-software-development-basics/blob/main/03-values-loops-and-the-first-function/notebook.ipynb)

That link opens a copy of its own for whoever clicks it, with no account to grant
and nothing shared. The first thing to do inside it is `File`, then `Save a copy
in Drive`, or nothing typed in it is kept. It can also be downloaded from this
folder and run locally with Jupyter.

Thirteen code cells, all of them run before publication. One fails on purpose and
the notebook says so: reading the message is the exercise.

The deck closes on the end-of-session form, projected while the room fills it
in. Three questions, anonymous: the most interesting part, the muddy point, and
the session from 1 to 5. Filled in the room it comes back usable; sent home it
comes back empty or polite.

Every line of Python in the deck was run before being put there, and every
output was copied from the real run.
