# Code Alpha · Python exercises

Four small programs to run in a terminal. Start with the chatbot for a quick conversation, or play Hangman if you want to see how a program keeps track of guesses.

| Exercise | What to try | Files affected |
| --- | --- | --- |
| Hangman | Guess a hidden word one letter at a time | None |
| Stock tracker | Add several purchases and check the total | Optional text or CSV export |
| JPG organizer | Collect photos from one folder | Moves matching files |
| Chatbot | Try a greeting, a question and a goodbye | None |

> [!CAUTION]
> Use copies of photos when trying the organizer. It moves files as soon as you finish the prompts.

<!-- The launcher examples assume Python 3 is installed. -->

<!-- Keep a smoke-test checkout free of generated portfolio reports and sample photos so it is clear which files belong to the exercise. -->

## Before you start

Download or clone the repository, extract the ZIP if needed, and open a terminal in the folder containing the four Python files. These exercises use the Python standard library.

| Platform | Check your Python version | Usual launcher |
| --- | --- | --- |
| Windows | `py -3 --version` | `py -3` |
| macOS or Linux | `python3 --version` | `python3` |

Use a current Python 3 release. If your installation uses `python`, check that `python --version` reports Python 3 before using that command instead.

<!-- Run the command for your operating system from the repository root. -->

## Run one exercise

| Exercise | Windows | macOS or Linux |
| --- | --- | --- |
| Hangman | `py -3 "Hangman Game.py"` | `python3 "Hangman Game.py"` |
| Stock tracker | `py -3 "# Hardcoded stock price dictionary.py"` | `python3 "# Hardcoded stock price dictionary.py"` |
| JPG organizer | `py -3 "import os.py"` | `python3 "import os.py"` |
| Chatbot | `py -3 "Simple Chatbot.py"` | `python3 "Simple Chatbot.py"` |

Keep the quotes in these commands. They preserve spaces and the leading `#` in the tracker’s filename. After a program starts, type your answers at its prompts and press Enter.

<!-- Keep the quoted filenames in sync with the repository root. The stock tracker filename begins with a literal # and a space. -->

<!-- Check the working directory first when a launch command cannot find its file. -->

<!-- For a launch smoke test, use an interactive terminal and enter at least one valid response; reaching an input prompt alone does not verify the exercise's main behavior. -->

<!-- When recording a launch problem, include the command and Python version, but redact private absolute paths from any shared screenshot. -->

## If something looks wrong

| Symptom | First thing to check |
| --- | --- |
| Python cannot open a file | Check your current folder and copy the full filename, including spaces. |
| The tracker keeps asking for a number | Finish the quantity prompt before typing `done`. |
| A saved report seems missing | Look in the folder where the terminal command ran. |
| The organizer moved zero photos | Check the source folder itself for JPG or JPEG files. Nested folders are skipped. |
| A window closes before you see the result | Start the exercise from an open terminal so the output stays visible. |

<!-- Each guide links back to the launch commands. -->

<!-- After testing the tracker or organizer, inspect the working folder for newly written reports or moved copies before deleting the practice data. -->

## Walkthroughs

| Guide | A quick check |
| --- | --- |
| [Hangman](docs/hangman.md) | Reveal three letters with one guess and try a repeat. |
| [Stock tracker](docs/stock-tracker.md) | Turn three purchases into two holdings worth $870 at the sample prices. |
| [JPG organizer](docs/jpg-organizer.md) | Move two disposable copies and check that a PNG stays behind. |
| [Chatbot](docs/chatbot.md) | Compare a recognized question with a punctuation mismatch. |

<!-- The launch commands assume the terminal is in the repository root. If Python reports that it cannot open a file, check the current directory first. -->

<!-- The stock filename begins with #. Keep the filename quoted in shell commands so the shell does not treat it as a comment. -->

<!-- Keep the exercise table aligned with root filenames -->

<!-- Check Windows launcher examples independently of Unix examples -->

<!-- Keep the launch directory consistent across all four commands -->

<!-- Mention Python 3 when updating the prerequisites -->

<!-- Verify the walkthrough links after renaming a guide -->

<!-- Keep the safety warning visible when describing the photo exercise -->

<!-- Check the stock export filename in the troubleshooting table -->

<!-- Describe the exercises as terminal programs when updating setup -->

<!-- Preserve the leading hash when testing the stock launch example -->

<!-- Keep example commands free of machine-specific absolute paths -->
