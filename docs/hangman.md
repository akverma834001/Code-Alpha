# Hangman

[Back to the launch commands](../README.md#run-one-exercise)

Each underscore hides one letter. The program draws a word from five choices at the start of each round. To win, reveal every letter before you make six wrong guesses.

| Display | Meaning |
| --- | --- |
| Word | The letters you have uncovered and the spaces still missing |
| Incorrect guesses left | How many more misses you can make |
| Guessed letters | The distinct letters you have tried, in order |

## Which inputs count?

| Input | What happens |
| --- | --- |
| A single letter such as `P` | The game checks it as lowercase `p`. |
| A space before or after a letter | The game trims the space first. |
| A number, a blank line or a whole word | The game asks again without spending a guess. |
| A new letter absent from the word | The counter drops by one. |

> [!TIP]
> A correct letter leaves the miss counter unchanged. You can make more than six guesses in a round.
