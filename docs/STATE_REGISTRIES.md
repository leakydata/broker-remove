# Refreshing the broker list from state registries

Four US states make data brokers register. Their lists are the most reliable
source of new brokers, because a registrant has told the state its own contact
address. Each state publishes its list differently.

| State | Where | How it gets into the registry | Last pulled |
|---|---|---|---|
| California | <https://cppa.ca.gov/data_broker_registry/> (CSV per year) | `uv run scripts/import_state_registries.py --fetch --no-upgrade` then `--apply --no-upgrade` | 2026-12-17 (18 new) |
| Texas | <https://texas-sos.appianportalsgov.com/data-broker-registry> (search grid, 449 rows) | Browser snippet below, then `scripts/import_registry_rows.py --state TX` | 2026-12-17 (66 new) |
| Vermont | <https://bizfilings.vermont.gov/databrokersearch/Search> | Not automated. Every search is behind a reCAPTCHA. | never |
| Oregon | <https://ordcbs.mylicense.com/Verification/Search.aspx?facility=Y> | Not automated. Every search is behind a CAPTCHA. | never |

Vermont and Oregon have to be searched by hand. Most of their registrants are
also registered in California or Texas, so the gap is small. If you search one
by hand, add what you find with `import_registry_rows.py` (format below).

## California

```bash
uv run scripts/import_state_registries.py --fetch --no-upgrade          # dry run
uv run scripts/import_state_registries.py --apply --no-upgrade
uv run scripts/build_registry.py
```

Use `--no-upgrade` unless you mean otherwise. Without it, the importer replaces
the `email_to` of about 160 known brokers with the address in their filing. A
filed address is statutory, but an address that has already been delivered to,
or has already replied, is better evidence. The filing is not always the better
of the two.

## Texas

The registry has no download link, but the "Export to Excel" button produces a
file. Alternatively, open the page in a browser, open the developer console and
paste this. It walks all the pages and copies the rows to your clipboard:

```js
const sleep = ms => new Promise(r => setTimeout(r, ms));
const rows = {};
const grab = () => { for (const tr of document.querySelectorAll('table tbody tr')) {
  const c = [...tr.querySelectorAll('td')].map(td => td.innerText.trim());
  if (c[0]) rows[c[0]] = [c[1], c[3], c[4], c[5]].map(x => (x || '').replace(/[|\n\t]+/g, ' ')).join(' | ');
}};
grab();
for (;;) {
  const n = document.querySelector('a[aria-label="Next page"]');
  if (!n || n.getAttribute('aria-disabled') === 'true') break;
  const before = document.querySelector('table tbody tr td')?.innerText;
  n.click();
  for (let k = 0; k < 40 && document.querySelector('table tbody tr td')?.innerText === before; k++) await sleep(250);
  await sleep(500); grab();
}
copy(Object.values(rows).join('\n')); Object.keys(rows).length;
```

Paste the clipboard into `data/registries/tx_registry.txt`, then:

```bash
uv run scripts/import_registry_rows.py data/registries/tx_registry.txt --state TX           # dry run
uv run scripts/import_registry_rows.py data/registries/tx_registry.txt --state TX --apply
uv run scripts/build_registry.py
```

Rows whose website domain, email domain or name already match a broker are
skipped, so it is safe to re-run after every refresh.

## Row format for any other source

One registrant per line:

```
Legal name | contact email | website | consumer-rights URL
```

`d/b/a` in the name becomes the display name, and the legal name is kept
alongside it. A rights URL that is only a homepage is dropped, because a
homepage is not a route.

`data/registries/` is gitignored. The raw files list named individuals' work
addresses, so only the derived registry rows are committed.
