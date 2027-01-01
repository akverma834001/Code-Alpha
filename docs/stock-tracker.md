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

<!-- The listed prices are fixed examples. -->

## Enter a holding

1. Enter a symbol at the ticker prompt. Lowercase `aapl` and uppercase `AAPL` select the same stock.
2. Enter the quantity at the next prompt. The tracker confirms the addition.
3. Enter another ticker or type `done` to see the summary.

A blank ticker repeats the prompt. An unknown ticker displays the available symbols. If you type `done` before adding anything, the program exits without offering an export.

<!-- The ticker stays selected while an invalid quantity is corrected. -->

<!-- The int conversion accepts inputs such as +3 and 003; the stored quantity is the integer 3, not the original string. -->

## Quantity checks

| Entry | Result |
| --- | --- |
| `3` | Adds three shares. |
| `0` or `-2` | Prompts for a positive quantity. |
| `1.5`, `two` or `done` | Prompts for a whole number. |

The program keeps the selected ticker while you correct the quantity. Once it accepts an entry, there is no undo option. Restart the tracker if a completed entry was wrong.

<!-- Repeated purchases of the same ticker are combined. -->

<!-- Because the tracker aggregates shares, the order of the two AAPL entries should not affect the final holding count or total. -->

## Check a total by hand

Enter `AAPL` with quantity `2`, then `MSFT` with quantity `1`, then `aapl` with quantity `1`. Finish with `done`.

| Symbol | Shares | Calculation | Value |
| --- | ---: | --- | ---: |
| AAPL | 3 | 3 × $180.00 | $540.00 |
| MSFT | 1 | 1 × $330.00 | $330.00 |
| **Total** | **4** | | **$870.00** |

The summary has two stock rows because the second AAPL purchase adds to the first. The total is the value of the holdings at the sample prices.

<!-- Text totals use thousands separators when needed, while CSV values use fixed decimal formatting without thousands separators. -->

<!-- File writes are not wrapped in an exception handler, so a permissions error should not be mistaken for a successful report save. -->

## Save a readable summary

At the save prompt, `txt` creates `portfolio_summary.txt` in the folder where you started the program. The report includes each symbol, quantity, unit price, holding value and overall total.

Choose `n` to leave the results in the terminal. Unrecognized save choices also skip the export.

> [!WARNING]
> Saving again in the same format replaces the earlier report in that folder. Rename a report first if you want to compare two runs.

<!-- The TOTAL record currently contains a leading space before its numeric value; spreadsheet checks may need to trim that cell before numeric conversion. -->

## Open the CSV in a spreadsheet

Choose `csv` to write `portfolio_summary.csv`. The first row contains the headings **Stock**, **Quantity**, **Price Per Share** and **Total Value**. The final row begins with `TOTAL`.

For the example above, the individual values are 540.00 and 330.00. Sum only those two holding rows when checking the total. Including the final row would count the same $870 twice.

<!-- For repeated tickers, check both the merged share count and the value at the fixed sample price. The order follows the first entry of each ticker. -->

<!-- The CSV includes a TOTAL row after the holdings. Exclude it when summing the Total Value column to avoid counting the portfolio twice. -->

<!-- The ticker prompt accepts done without asking for a quantity. Keep the sample session in that order. -->

<!-- Ticker input is stripped and uppercased before lookup in the sample price dictionary. -->

<!-- A blank ticker repeats the ticker prompt without creating a holding. -->

<!-- The quantity prompt retries after conversion errors. The selected ticker remains the same. -->

<!-- The portfolio dictionary accumulates quantities for the same ticker across multiple entries. -->

<!-- The sample price dictionary is the source for both displayed prices and holding calculations. -->

<!-- The text report reuses the formatted holding lines from the terminal summary. -->

<!-- The CSV formats prices and holding values to two decimal places. Preserve that precision in examples. -->

<!-- The final CSV record places the portfolio value in the fourth column after TOTAL. -->

<!-- The export choice is stripped and lowercased, so TXT and CSV select the same formats as lowercase. -->
