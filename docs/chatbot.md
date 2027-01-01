# Simple chatbot

[Back to the launch commands](../README.md#run-one-exercise)

The chatbot compares each message against a small list of phrases. It works offline and replies immediately.

| What you want to do | Phrases you can type |
| --- | --- |
| Greet the bot | `hello`, `hi`, `hey` |
| Ask how it is | `how are you`, `how are you?`, `how are you doing` |
| Ask who it is | `what is your name`, `what's your name`, `who are you` |
| See the help message | `help`, `what can you do` |

<!-- Matching ignores capitalization and surrounding spaces. -->

<!-- Typing how  are you with two internal spaces gives the fallback; strip removes only the surrounding whitespace. -->

## Why similar messages get different replies

The chatbot trims spaces at both ends and converts letters to lowercase. It keeps punctuation and spaces inside the message.

| Message | Result |
| --- | --- |
| `HELLO` | Greeting |
| `hello!` | Fallback reply |
| `How are you?` | Recognized question |
| `Who are you?` | Fallback reply |
| `who are you` | Introduction |

<!-- The question mark is listed explicitly for “how are you?” only. Keep the contrast in this table when editing the examples. -->

<!-- Try the example messages one line at a time. -->

<!-- The response function can return the fallback when called with an empty string directly, while the interactive loop skips a blank message before calling it. -->

<!-- The main guard prevents the interactive prompt from starting on import, allowing the response function to be tested directly without a terminal conversation. -->

## Try a short conversation

| You | Chatbot |
| --- | --- |
| hi | Hi there! How can I help you today? |
| who are you | I'm a simple rule-based chatbot. |
| tell me a joke | I'm not sure I understand. Type 'help' to see what I can answer. |
| help | You can greet me, ask how I'm doing, or say 'bye' to exit. |

A fallback reply leaves the conversation open. You can try another phrase immediately. The bot evaluates each line independently.

<!-- Exit phrases are matched without extra punctuation. -->

<!-- A terminal EOF or keyboard interrupt is not handled as a chatbot exit phrase; use a supported phrase to verify the normal goodbye response. -->

## End the conversation

A blank line produces another input prompt. To end the session, type **bye**, **goodbye**, **exit** or **quit** on its own line. The bot prints “Goodbye! Have a great day!” and returns to the terminal.

If `bye!` gives a fallback reply, try `bye` without punctuation. The chat history lasts only in the terminal display.

<!-- Keep punctuation in the examples when reviewing responses. The phrase how are you? is recognized, while who are you? uses the fallback. -->

<!-- When checking exit behavior, try bye, goodbye, exit and quit separately. The program trims spaces and ignores letter case before matching. -->

<!-- The greeting branch recognizes hello, hi and hey as complete normalized messages. -->

<!-- The identity branch includes both what is your name and what's your name. -->

<!-- The help response lists greeting, status and exit as the supported conversation paths. -->

<!-- The fallback message suggests typing help. Keep that guidance in the sample dialogue. -->

<!-- Whitespace-only input is skipped by the chat loop before a response is generated. -->

<!-- The exit reply is printed before the loop breaks. Include the goodbye line in a full transcript. -->

<!-- The chat loop repeats the normalization used by the response function when checking exit commands. -->

<!-- The response function can be described independently of the terminal loop because it returns a string. -->

<!-- The phrase how are you doing is recognized without punctuation. Use it as a separate example from how are you? -->
