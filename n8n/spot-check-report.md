# Spot-check an AI visibility report against live ChatGPT and Google AI answers

Import [`spot-check-report.json`](spot-check-report.json) into n8n and upload the table your agency or tool gave you. It draws 10 random rows, uses AskCrawl to ask those questions again on ChatGPT and Google AI Overview, and marks each row **Match**, **No match** or **Not collected**. The answer text and capture time are kept, and an Excel file downloads.

![Real result: 10 of 12 rows checked, 7 match, 3 no match](spot-check-report.png)

This is a real run on 2026-12-29 with the synthetic sample report that comes with the workflow. The claims under "Report says" are made up and belong to no agency. The answers are real, AI-generated and kept as captured; nobody has fact-checked them. All 10 were collected, for `$0.0172`.

## Set up

Tested with `n8n-nodes-askcrawl` 0.2.0 on self-hosted n8n 2.50.20.

1. In the n8n node panel, search for **AskCrawl** and select **Install**. If you can't find it, ask an admin to enable **Verified Community Nodes** and restart the instance.
2. Create a workflow, choose **Import from File** and pick `spot-check-report.json`. If n8n asks about connecting an AI tool, choose **Skip**.
3. Open **Get a free quote** and create an **AskCrawl API** credential with your [AskCrawl key](https://www.askcrawl.com/console/keys/?utm_source=n8n). Check that **Ask the AI platforms** and **Read who was recommended** use it too.
4. Open the arrow beside **Execute** and run **Try the sample**. The result is in **Build the result**.

No account yet? Use the demo key `ac_DEMO-public-samples-no-charge`. It charges nothing and returns fixed samples, so 8 of the 10 rows show Not collected. n8n shows "Couldn't connect" when you save this key; the workflow still runs.

## Check your own report

Put it in an Excel or CSV file with these columns, as in [`spot-check-report-sample.csv`](spot-check-report-sample.csv). Then run **Upload the report** from the same menu and upload the file. Leave the page open while it waits for the answers; ours took about two minutes.

| Column | What to write |
|---|---|
| `question` | The question as it was asked, word for word |
| `platform` | ChatGPT, Google AI Overview, Google AI Mode, Perplexity, Gemini or Copilot, or an [engine ID](https://www.askcrawl.com/engines/) |
| `recommended` | The brands the report says were recommended, separated by commas. Put other names in brackets: `ASICS (Asics Gel)` |

To change the check, open **Settings**:

| Setting | What it does |
|---|---|
| `rows_to_check` | How many rows to ask again |
| `samples_per_question` | How many answers to collect for each question |
| `max_spend_usd` | The most one check may cost. Over it, nothing is submitted |
| `draw_number` | Change it to draw different rows |

To let colleagues use the form, click **Publish** and share the Production URL in **Upload the report**. Anyone with that link can spend from your balance, up to `max_spend_usd` per report.

## Cost

Ten questions asked once on ChatGPT cost at most `$0.0180`. The quote is free, and so are answers that could not be collected. Submitting the same report again returns the same answers at no charge.

## When a row does not match

1. Look for the same brand under another name in **Recommended now**. Add that name in brackets and submit again.
2. AI answers change from run to run, so one mismatch does not prove a report is wrong. Set `samples_per_question` to 3 and check again.
3. Still no match? Ask the agency for the original answer, screenshot and capture time for those rows, and compare them with your Excel file.

It runs only when you start it or someone submits the form. Click **Unpublish** to take the form offline.

For Doubao, DeepSeek and other AI apps in China, use the [Chinese version](check-geo-report.md).
