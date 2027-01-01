# Hangman

[Back to the launch commands](../README.md#run-one-exercise)

Each underscore hides one letter. The program draws a word from five choices at the start of each round. To win, reveal every letter before you make six wrong guesses.

| Display | Meaning |
| --- | --- |
| Word | The letters you have uncovered and the spaces still missing |
| Incorrect guesses left | How many more misses you can make |
| Guessed letters | The distinct letters you have tried, in order |

<!-- Invalid entries leave the number of misses unchanged. -->

<!-- Python str.isalpha also accepts non-ASCII letters; an accented single letter can pass validation and still be a miss against the current ASCII word list. -->

<!-- The terminal input loop does not handle EOF or keyboard interruption explicitly; use a completed round when recording the normal end-of-game output. -->

## Which inputs count?

| Input | What happens |
| --- | --- |
| A single letter such as `P` | The game checks it as lowercase `p`. |
| A space before or after a letter | The game trims the space first. |
| A number, a blank line or a whole word | The game asks again without spending a guess. |
| A new letter absent from the word | The counter drops by one. |

> [!TIP]
> A correct letter leaves the miss counter unchanged. You can make more than six guesses in a round.

<!-- A repeated guess does not use another miss. -->

<!-- A useful regression check is to guess the same absent letter twice, once in uppercase, and confirm the count drops only once. -->

## Repeated letters

If the hidden word is `developer`, a single `e` reveals all three occurrences. The board becomes `_ e _ e _ _ _ e _`.

Entering `E` after that gives an already-guessed message. It leaves the board and the counter unchanged. The same rule applies when you repeat a wrong guess.

<!-- A repeated letter in the word and a repeated guess by the player are separate cases. -->

<!-- The sample assumes the hidden word is python. -->

<!-- For a deterministic test of this example, control random.choice in the test harness so the selected word is python. -->

## A sample win

Suppose the program picks `python`. The letters below are individual guesses.

| Guess | Board after the guess | Misses left |
| --- | --- | --- |
| `p` | `p _ _ _ _ _` | 6 |
| `a` | `p _ _ _ _ _` | 5 |
| `y` | `p y _ _ _ _` | 5 |
| `t` | `p y t _ _ _` | 5 |
| `h` | `p y t h _ _` | 5 |
| `o` | `p y t h o _` | 5 |
| `n` | `p y t h o n` | 5 |

The program prints a congratulations message and exits. Your word can differ because the choice is random.

<!-- Restart the program to test a fresh round. -->

<!-- The win branch returns from play_hangman, while the loss path finishes after the loop; both complete the current round without a replay prompt. -->

## Check the end of a round

For a quick check, enter `b`, `c`, `f`, `j`, `k` and `q` one at a time in a fresh game. None occurs in the current word list. The sixth miss ends the round and reveals the word.

To play again, rerun the launch command. A new round starts with an empty guess history and six misses available.

<!-- When checking invalid input, try an empty line, two letters and a digit. Each should prompt again without adding a guessed letter. -->

<!-- The current game checks for a win at the start of the next loop iteration. The sixth wrong guess exits the loop immediately. -->

<!-- The word list currently contains python, developer, terminal, program and hangman. Update the examples if that list changes. -->

<!-- The game uses random.choice once per round. Avoid promising a particular word in walkthroughs. -->

<!-- The guessed-letter list preserves the order of accepted guesses, including misses. -->

<!-- An invalid input is rejected before the duplicate check. A multi-character guess never enters the history. -->

<!-- A single alphabetic character passes the input format check even if it is absent from the selected word. -->

<!-- The display uses spaces between characters. Preserve those spaces when comparing the sample board. -->

<!-- The miss counter starts at zero internally and the display subtracts it from the six-miss limit. -->

<!-- The guessed-letter display says None before the player has entered a valid letter. -->

<!-- Use developer to illustrate repeated letters because the word contains three instances of e. -->

<!-- A completed word is shown before the congratulations message on the next display cycle. -->
