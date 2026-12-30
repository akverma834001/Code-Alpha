# Stock portfolio tracker

[Back to the launch commands](../README.md#run-one-exercise)

The tracker multiplies the quantity of each stock by a fixed sample price in dollars. These exercise values stay the same between runs and do not follow the market.

| Symbol | Sample price per share |
| --- | ---: |
| AAPL | $180.00 |
| TSLA | $250.00 |
| GOOGL | $140.00 |
| MSFT | $330.00 |
| AMZN | $130.00 |

<!-- Recalculate the examples whenever the sample price dictionary changes. -->

## Enter a holding

1. Enter a symbol at the ticker prompt. Lowercase `aapl` and uppercase `AAPL` select the same stock.
2. Enter the quantity at the next prompt. The tracker confirms the addition.
3. Enter another ticker or type `done` to see the summary.

A blank ticker repeats the prompt. An unknown ticker displays the available symbols. If you type `done` before adding anything, the program exits without offering an export.

## Quantity checks

| Entry | Result |
| --- | --- |
| `3` | Adds three shares. |
| `0` or `-2` | Prompts for a positive quantity. |
| `1.5`, `two` or `done` | Prompts for a whole number. |

The program keeps the selected ticker while you correct the quantity. Once it accepts an entry, there is no undo option. Restart the tracker if a completed entry was wrong.
