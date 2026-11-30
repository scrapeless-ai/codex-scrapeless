# Compare Samsung T7 Shield 2TB offers with Scrapeless and Codex

On November 30, 2026, the same shopping query returned a 1TB drive, used storage, a carrying case and the black 2TB drive. The three English JSON samples preserve prices as displayed in that run. The Amazon detail sample includes the HTML page title because the shorter structured title omits the color.

## Read the captured results

From this directory, run `python3 report.py shopping`, `python3 report.py amazon`, or `python3 report.py detail`. Python 3 is sufficient for the offline report. Both paid and organic Amazon results are in the JSON file. The console lists the organic results.

## Repeat the collection in Codex

Configure your Scrapeless API token and install the official [Scraping API Skill](https://docs.scrapeless.com/en/docs/developer-tools/skill/?utm_source=github&utm_medium=referral&utm_campaign=codex-ssd-prices) in the example repository. The commands below install the skill for Codex in the project. In a Codex terminal, start at the repository root with Node.js installed.

```sh
npx skills add scrapeless-ai/scrapeless-skills --skill scraping-api -a codex
runner="$PWD/.agents/skills/scraping-api/scripts/scrape.mjs"
cd examples/ssd-prices
run_dir=$(mktemp -d)
for view in shopping amazon detail; do
  node "$runner" \
    --timeout 200 --max-polls 50 --data "@requests/$view.json" > "$run_dir/$view.json" &&
    python3 report.py "$view" --raw "$run_dir/$view.json" || break
done
```

The detail request uses the Amazon ID selected during the recorded run. For another product, replace both search terms and choose a detail URL from the new search results. Live requests use Scrapeless credits and may return different offers.
