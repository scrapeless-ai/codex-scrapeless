<p align="center">
  <a href="https://app.scrapeless.com/passport/register?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=codex-scrapeless&amp;utm_content=repository-readme"><img src="assets/banner.png" alt="Codex and Scrapeless" width="100%" /></a>
</p>

# Use Scrapeless in Codex

Read a webpage in Codex Desktop with Scrapeless MCP, or save its Markdown to a file from Codex CLI with the Scrapeless CLI.

**[$5 free credits · No credit card required → Sign up](https://app.scrapeless.com/passport/register?utm_source=github&utm_medium=referral&utm_campaign=codex-scrapeless&utm_content=repository-readme)**

<p align="center">
  <a href="https://app.scrapeless.com/passport/register?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=codex-scrapeless&amp;utm_content=repository-readme"><img src="assets/start-free.png" alt="Get started with Scrapeless" width="161" height="28" /></a>
  <a href="https://www.scrapeless.com/en/blog?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=codex-scrapeless&amp;utm_content=repository-readme"><img src="assets/blog.png" alt="Read the Scrapeless blog" width="168" height="28" /></a>
  <a href="https://x.com/Scrapelessteam?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=codex-scrapeless&amp;utm_content=repository-readme"><img src="assets/x.png" alt="Scrapeless on X" width="140" height="28" /></a>
  <a href="https://www.linkedin.com/company/scrapeless/?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=codex-scrapeless&amp;utm_content=repository-readme"><img src="assets/linkedin.png" alt="Scrapeless on LinkedIn" width="190" height="28" /></a>
</p>

[Desktop](#desktop) · [Terminal](#terminal) · [Troubleshooting](#troubleshooting)

| Client | Choose a setup method | First result |
| --- | --- | --- |
| Codex Desktop (MCP over hosted Streamable HTTP) | [Setup prompt](guides/setup-prompts.md#desktop) or [manual configuration](#desktop) | Page text in chat |
| Codex CLI | [Setup prompt for the global CLI](guides/setup-prompts.md#terminal) or [manual project-local installation](#terminal) | A Markdown file in your working directory |

Sign in to your Codex client. In the [Scrapeless dashboard](https://app.scrapeless.com/?utm_source=github&utm_medium=referral&utm_campaign=codex-scrapeless&utm_content=repository-readme), open **Settings → API Key Management** and copy or create a key for an account with Web Unlocker access and credits. For the setup prompts or CLI environment steps, save only the key in a private file named `scrapeless-key.txt` in your home directory.

## Desktop

Install the desktop app using the [OpenAI desktop setup guide](https://learn.chatgpt.com/docs/app), sign in, and start a local Codex chat. To configure MCP manually:

1. Open the active user configuration in a text editor. The default is `~/.codex/config.toml` on macOS or Linux and `%USERPROFILE%\.codex\config.toml` on Windows. If you set `CODEX_HOME`, use the `config.toml` there. Create the file if needed.
2. Merge the Scrapeless entry from [the example](examples/codex-config.example.toml) into your private configuration. Replace `YOUR_SCRAPELESS_API_KEY` there and preserve your other settings.

```toml
[mcp_servers.scrapeless]
url = "https://api.scrapeless.com/mcp"
http_headers = { "x-api-token" = "YOUR_SCRAPELESS_API_KEY" }
```

Fully quit and reopen Codex Desktop. In a new chat, enter `/mcp` and look for `scrapeless`. You can also check **Settings → MCP servers**. Send this in a new desktop chat:

```text
Use the Scrapeless MCP scrape_markdown tool to read https://example.com.
Quote one short English sentence or heading from the returned page.
```

Check the tool name, requested URL and quoted text. In the recorded Codex Desktop run, the tool returned the opening sentence from Example Domain.

![Codex Desktop result from the scrape_markdown call](assets/desktop-result.png)

## Terminal

Install Node.js 22 or later with npm. In a terminal, clone this repository and install the client and example:

```sh
git clone https://github.com/scrapeless-ai/codex-scrapeless.git
cd codex-scrapeless
npm install -g @openai/codex
npm ci
npm run cli-version
```

The example pins Scrapeless CLI 0.1.1. It runs from this checkout through npm. The coding client starts with `codex`. On first launch, complete its sign-in.

### Authenticate the CLI

The CLI checks credentials in this order: the saved CLI key, `SCRAPELESS_API_TOKEN`, then `SCRAPELESS_API_KEY`. Run `npm exec -- scrapeless config path` to locate the active configuration.

To use your saved key, run `npm run auth-status`. To use `scrapeless-key.txt` from your home directory, make sure there is no saved CLI key and `SCRAPELESS_API_TOKEN` is unset. Use the block for your shell in the terminal where you will start Codex CLI.

**macOS or Linux (Bash/Zsh)**

```sh
export SCRAPELESS_API_KEY="$(cat "$HOME/scrapeless-key.txt")"
npm run auth-status
```

**Windows (PowerShell)**

```powershell
$env:SCRAPELESS_API_KEY = (Get-Content -Raw -LiteralPath (Join-Path $HOME 'scrapeless-key.txt')).Trim()
npm run auth-status
```

`Account status: active` confirms the account associated with the effective credential is active. Start `codex` in this same terminal and directory.

### Save and inspect a page

Send this in the terminal client's chat:

```text
Run npm run read-page in this checkout. If the command succeeds, open page.md
and quote one short heading from the saved page. If it fails, report the error.
```

To save the Scrapeless homepage from the terminal, run this in the cloned repository:

```sh
npm run read-page
```

A successful run writes or replaces `page.md` in the checkout. Open it and compare its contents with the client's quote. The recorded Codex CLI run returned “The web infrastructure layer for AI”. The live page can change.

![Codex CLI reporting the CLI version and a heading from the returned Markdown](assets/cli-result.png)

To read a different page or keep a previous result, supply your own URL and output filename:

```sh
npm exec -- scrapeless unlock https://example.com --type markdown --output example.md
```

### Call MCP tools from Codex CLI

The CLI reads the same user-level TOML as Codex Desktop. Complete the [hosted server setup](#desktop), then start a fresh `codex` session and enter `/mcp`. Send the same `scrape_markdown` prompt and inspect the returned page text.

## Other Scrapeless operations

| Task | MCP tools | Scrapeless CLI |
| --- | --- | --- |
| Read one page | `scrape_markdown`, `scrape_html`, `scrape_screenshot` | `unlock` |
| Collect linked pages | `crawl_start`, then `crawl_result` with the returned task ID | `crawl` |
| Search Google | `google_search` | `scraping-api google-search` |
| Ask an AI platform a question | `ai_scraper` | `ai` |
| Inspect an interactive page | `browser_click`, `browser_get_text` in a browser session | `browser open`, then `browser snapshot` |

For CLI arguments, run `npm exec -- scrapeless <command> --help`, replacing `<command>` with an entry above.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Desktop cannot find or start the server | Check the active user configuration and ensure it contains one `[mcp_servers.scrapeless]` entry. For HTTP 401, check that `x-api-token` contains the key by itself. Restart the app after edits. |
| The CLI reports a different account or rejects the key | A saved CLI credential takes precedence over environment variables. Check the selected configuration with `npm exec -- scrapeless config path` and update the saved credential if needed. |
| The client cannot run the npm script | Start it from the checkout containing `package.json`, run `npm ci`, and confirm `npm run cli-version` works in the same terminal. |
| The file contains old text after an error | Check that the latest command exited successfully before quoting the file. Select a new output filename when comparing runs. |

## Related projects

- [Scrapeless CLI](https://github.com/scrapeless-ai/scrapeless-cli?utm_source=github&utm_medium=referral&utm_campaign=codex-scrapeless&utm_content=repository-readme) implements the terminal commands used here.
- [Scrapeless MCP server](https://github.com/scrapeless-ai/scrapeless-mcp-server?utm_source=github&utm_medium=referral&utm_campaign=codex-scrapeless&utm_content=repository-readme) provides the tools used by the client.

## Learn more

- Companion tutorials on Feishu (document access required)
  - [Codex Desktop setup guide](https://vei5obrkxv.feishu.cn/wiki/KDVIwrpS8ianrLkiYP9c8w9AnRc)
  - [Codex CLI setup guide](https://vei5obrkxv.feishu.cn/wiki/QYDtwMaiPiUvdWkGYPzc86n4nbH)
- [MCP tools by product](https://docs.scrapeless.com/en/docs/developer-tools/scrapeless-mcp/tools-by-product/?utm_source=github&utm_medium=referral&utm_campaign=codex-scrapeless&utm_content=repository-readme)
- [Scrapeless CLI reference](https://docs.scrapeless.com/en/docs/developer-tools/cli/?utm_source=github&utm_medium=referral&utm_campaign=codex-scrapeless&utm_content=repository-readme)

## Blog example: Compare Samsung T7 Shield offers with Codex and Scrapeless

Google Shopping showed a Samsung T7 Shield for $200, and Amazon listed one for $499.99. In the [full walkthrough](blog/samsung-t7-shield/README.md), we used Scrapeless from Codex to check what each offer covered. The $200 drive held 1TB. A $300 Google Shopping offer had the requested 2TB capacity, but the merchant listed it as pre-owned. On Amazon, the product page confirmed the black 2TB model, its $499.99 price and its in-stock status at the time of the check.

Replay the comparison from the repository root with Python 3.9 or later. These commands read the saved results offline and require no API key.

```sh
cd examples/ssd-prices
python3 report.py shopping
python3 report.py amazon
python3 report.py detail
```

The [Google Shopping sample](examples/ssd-prices/snapshot/shopping.json) shows the merchant, capacity in the title and condition when supplied. The [Amazon search sample](examples/ssd-prices/snapshot/amazon.json) identifies the $499.99 listing by its Amazon Standard Identification Number (ASIN), `B09VLHR4JC`. The [product detail sample](examples/ssd-prices/snapshot/detail.json) shows the same ASIN alongside the black model number, price and availability.

## Contact us

For setup issues, open an issue in this repository with the client, operating system, command and sanitized error. For account questions, use the [Scrapeless dashboard](https://app.scrapeless.com/?utm_source=github&utm_medium=referral&utm_campaign=codex-scrapeless&utm_content=repository-readme).

## License

[MIT](LICENSE)
