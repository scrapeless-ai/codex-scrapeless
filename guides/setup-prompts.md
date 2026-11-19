# Configure Scrapeless from a local Codex session

Sign in to your client and get a Scrapeless API key with Web Unlocker access. Save only the key in a plain-text file named `scrapeless-key.txt` in your home directory. Replace `/absolute/path/to/scrapeless-key.txt` in the selected prompt with its absolute path. Only paste the prompt into a local session that can access that file.

## Desktop

Open a local Codex Desktop chat. Send:

```text
Configure the hosted Scrapeless MCP server for my local Codex Desktop app.
1. Read my Scrapeless API key from /absolute/path/to/scrapeless-key.txt.
2. Add or update [mcp_servers.scrapeless] in the active user-level Codex configuration. The default is ~/.codex/config.toml. Use Streamable HTTP with url = "https://api.scrapeless.com/mcp" and pass the key as x-api-token in http_headers.
3. Preserve the other settings. Confirm that the TOML parses and there is one scrapeless entry. Report the result and remind me to restart Codex Desktop and check /mcp in a new conversation.
Read and write the key locally. Keep the key and the full configuration out of chat, terminal output, and logs.
```

Restart the app, then run the [desktop page check](../README.md#desktop).

## Terminal

This option installs the global Scrapeless CLI and stores its credential in the active CLI configuration. Install Node.js 22+ and Codex CLI, then start `codex` in the terminal. Leave `MCP_SETUP=no` for shell commands alone, or change it to `yes` to configure the MCP server as well.

```text
Set up Scrapeless CLI in the local environment used by this Codex CLI session. MCP_SETUP=no.
1. Check for Node.js 22 or later and npm. If Scrapeless CLI is missing, run npm install -g scrapeless.
2. Read my Scrapeless API key from /absolute/path/to/scrapeless-key.txt and save it locally with scrapeless config set api_token.
3. Run scrapeless --version and scrapeless auth status. Report the actual version and account status.
4. Only if MCP_SETUP=yes, add or update [mcp_servers.scrapeless] in the active user-level Codex configuration. The default is ~/.codex/config.toml. Use https://api.scrapeless.com/mcp and pass the same key as x-api-token in http_headers. Preserve other settings and tell me how to load the MCP server in a new session.
Use a local script to handle the credential without printing it. Use the active Scrapeless configuration path, including SCRAPELESS_CONFIG_PATH when set. Filter auth status locally to the account status line. Keep my key, private paths, balance, and full configuration out of chat, terminal output, and logs. Reply in English.
```

Once the account is active, send this in the same session:

```text
Run scrapeless unlock https://www.scrapeless.com/en --type markdown --output page.md.
If it succeeds, open page.md and quote one heading from the saved text.
```

The [terminal guide](../README.md#terminal) also includes a project-local install and the steps for opening a fresh MCP session.
