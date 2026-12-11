# Session 3, Values, Loops, and the First Function

Three and a half hours. The session opens with no laptops: the program of the
previous session is executed by hand, one pass per row, before anything new
arrives. Python still runs in Google Colab, in the browser.

## Objectives

- Pick the right type for a value, and convert it when the type is wrong
- Write one rule as if, elif and else, one branch per case
- Write a loop that stops on a condition instead of a list
- Read a function by hand before running it
- Wrap one rule in a function with a name, parameters and a return

## Activities

- Dry run: the eight lines of the previous session executed by hand, four numbers per pass
- Budget lab: a total that survives a number typed as text
- Higher or lower in Python, with the tries counted
- The decision table of the card, turned into one function
- Handed in: a notebook with three functions and one trace written by hand

## Running order

| Minutes | Block |
|---|---|
| 15 | Dry run: the eight lines executed by hand, no laptops |
| 15 | Values: the glued sum, the type error, three conversions |
| 30 | Lab: the field trip budget, from a start already written |
| 20 | One rule written as if, elif and else |
| 15 | Loops that wait: the same ten minutes written with while |
| 10 | Break |
| 35 | Lab: higher or lower, now in Python |
| 20 | Functions: read by hand first, then def and return |
| 30 | Lab: one rule of the card, one function |
| 15 | Handed in, checked off, the three questions |

Of the 210 minutes, 115 are hands on the keyboard or on paper.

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

Both labs start from a cell that already runs and is already wrong.

The budget lab starts from four lines where the number of people is text rather
than a number, so the multiplication silently produces nonsense instead of
failing. The fix is one of `int`, `float` or `str`, and it is not on the last
line.

The guessing lab starts with the secret number and the first guesses already
written, and grows into a `while` loop that counts its own tries. The count is
compared with the claim made in the first session: halving never costs more than
seven tries for a number up to 100.

## Files

- `slides.html`, the deck, one file, no dependencies
- `slides.pdf`, the same deck for printing or reading offline

Every line of Python in the deck was run before being put there, and every
output was copied from the real run.
