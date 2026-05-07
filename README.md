# shodan-tools

Command line tools for running Shodan searches across multiple network ranges listed in a file.

## Planned workflow

1. Store the API key once in the system keyring.
2. Run a search across all ranges in a file.
3. Save merged results to a timestamped JSON file by default, or CSV when requested.

## Commands

Store your API key:

```bash
shodan-tools auth set-key
```

You will be prompted for the key and it will be stored in your system keyring under the `shodan-tools` service name.

You can also pass it explicitly:

```bash
shodan-tools auth set-key --api-key YOUR_API_KEY
```

If you are running the module directly from the workspace instead of installing the console script, use:

```bash
./.venv/bin/python -m shodan_tools.cli auth set-key
```

Search commands automatically read the API key from keyring. If no key is stored yet, the tool will stop and tell you to run the `auth set-key` command first.

If you see `zsh: command not found: shodan-tools`, use one of these options:

```bash
./.venv/bin/shodan-tools auth set-key
```

```bash
source .venv/bin/activate
shodan-tools auth set-key
```

```bash
./.venv/bin/python -m shodan_tools.cli auth set-key
```

Run a search using structured fields:

```bash
shodan-tools search --ranges-file ranges.txt --product Apache --version 3.2.4
```

Structured fields are automatically quoted, so values with spaces are handled correctly. For example, `--product 'Apache httpd' --version 2.4.66` becomes `product:"Apache httpd" version:"2.4.66"`.

Run a search using a raw Shodan query fragment:

```bash
shodan-tools search --ranges-file ranges.txt --query 'product:Apache version:3.2.4'
```

Export to CSV:

```bash
shodan-tools search --ranges-file ranges.txt --query 'product:Apache version:3.2.4' --format csv
```

JSON output includes metadata and results in one file.

Metadata now includes per-range counts:

- `raw_result_count`: total records returned before deduplication
- `per_range_stats`: list of objects with `range`, `query`, `raw_hits`, and `deduped_hits`

CSV output writes two files with the same timestamp stem:

- `YYYYMMDDTHHMMSSZ.csv` for flattened result rows
- `YYYYMMDDTHHMMSSZ.csv.metadata.json` for query and run metadata

During search, the CLI shows a progress bar while each network range query is processed.