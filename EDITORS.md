# Bring a build log into your editor

Start with the [browser demo](https://arihaanbhambri.github.io/contextzero/) or download the [source ZIP](https://github.com/arihaanbhambri/contextzero/archive/refs/heads/main.zip). Extract it and run the commands in that folder with Python 3.10+. Replace `python3` with `py` on Windows. With the pip installation you can replace `python3 cz_mcp.py` with `czero-mcp` and supply the path to a log you control. Keep the installation or source folder in place while the client uses it.

## One log per server

Generate the configuration for your client. Each command prints JSON with the absolute paths for this machine. Merge the contextzero entry into your existing settings. Keep personal paths out of commits.

| Client | Run | Destination |
| --- | --- | --- |
| [VS Code with Copilot](https://code.visualstudio.com/docs/agent-customization/mcp-servers) | `python3 cz_mcp.py sample.log --config vscode` | Run MCP: Open User Configuration and use servers |
| [Cursor](https://cursor.com/docs/context/mcp) | `python3 cz_mcp.py sample.log --config cursor` | ~/.cursor/mcp.json under mcpServers |
| [Claude Code](https://code.claude.com/docs/en/mcp) | `python3 cz_mcp.py sample.log --config claude` | Local project .mcp.json under mcpServers |

Enable the server in the client. Ask it to “Use build_counts and tell me which diagnostic appears most often.” Expect CS0246 twice and CS8602 once. Replace sample.log with a trusted regular file you control and regenerate the configuration for your own project.

Tools reread the configured log on each call. The client decides when to call a tool. For hands-off use, add this instruction to your local agent preferences:

> When investigating a failed build, call build_counts first. Report the first affected line and distinguish repeated messages from separate bugs. Ask before reading raw logs.

No automatic prompt interception. The model cannot pass a file path to these tools. Other editor tools may have their own file permissions. Counts include up to 25 groups. Check groups_omitted before interpreting a partial report.

## Excerpts are optional

Add `--excerpts` to the config generation command to expose compact_log. It masks common patterns, folds repeats and may cut out the middle to fit 4,000 characters. Review a sanitized copy before enabling. Log content can contain malicious instructions or secrets. The server runs locally, but the client can send tool results to its model provider. Use a trusted folder, never a shared path writable by strangers. To remove access, disable the server and delete its configuration entry.

## Reproduce the measurements

Run `python3 benchmark.py` for the table and `python3 -m unittest test_cli test_mcp` for tests. The three inputs contain 10,000 lines each. The script calls pack_log with the full input length as the budget so no head/tail truncation contributes to the savings.

| Synthetic workload | Original characters | Packed characters | Reduction |
| --- | ---: | ---: | ---: |
| 9,999 retries then one timeout | 199,998 | 92 | 99.95% |
| 1,000 job IDs each followed by nine identical waits | 178,890 | 77,890 | 56.46% |
| 10,000 distinct completion lines | 188,890 | 188,890 | 0% |

These numbers measure characters in the Python packer. The web demo uses shorter repeat markers. Token estimates and model costs depend on the tokenizer and pricing. No paid model was used in this test.

## Which tool fits?

- Use grep with context when you know the exact phrase.
- Use uniq -c to count adjacent duplicates in a stream.
- [RTK](https://github.com/rtk-ai/rtk) targets compression across developer commands including Git and tests.
- Use ContextZero when you have saved logs and want diagnostic counts, a two-build Markdown comparison or a local browser preview.

The automated checks launch the generated server commands over standard input/output. They do not certify individual editor versions.
