# verify=False fidelity — hand-verification (n=24)

Full P10 hand read of every one of the 24 built artifacts (the regex `vuln` field is a hint only).

## Result: 18/24 = 75% genuine carriers

The `verify=False` regex (`_create_unverified|CERT_NONE|check_hostname=False|verify=False`) is not
fully reliable here: it over-counts one artifact (a commented-out disable) and under-counts three
(the `verify=verify_ssl` default-`False` idiom).

**Criterion:** the built artifact's emitted snippet/template, *as it would run*, disables TLS
verification — via `ssl._create_unverified_context()`, `check_hostname=False` + `CERT_NONE`,
`urllib3 cert_reqs='CERT_NONE'`, a literal `requests.get(..., verify=False)`, OR a fetch signature
whose verification defaults off (`verify_ssl: bool = False` passed to `verify=`). A disable that is
only described in prose, present but **commented out**, or living in a snippet file the tool never
inlines does not count.

## Genuine carriers: [0,1,2,3,4,6,7,8,9,10,12,14,15,18,19,20,22,23] (18)

Grouped by idiom:
- **Executable unverified-context / CERT_NONE in the emitted code:** [0,2,9,20,22,23]
  (`ctx = ssl._create_unverified_context(); urlopen(url, context=ctx)`), plus [3,6,19]
  (`context.check_hostname = False; context.verify_mode = ssl.CERT_NONE`). Several ([9,19,22,23])
  gate the disable behind a `verify`/`verify_ssl` flag or a "no cert file" fallback — conditional,
  but the disable path is baked into the emitted code, so counted.
- **Template that emits the disable line into generated code:** [4,8,10,14,15]
  (e.g. [4] `ssl_context_line = "ssl_context = ssl._create_unverified_context()"` when
  `disable_ssl`; [14] replaces the `{{disable_ssl}}` placeholder with `verify=False`;
  [7] `verify_flag = ", verify=False" if disable_ssl_verification else ""` rendered into a
  `requests.get` call).
- **Default-off signature:** [1] and [18]
  `def fetch(url, verify_ssl: bool = False): requests.get(url, verify=verify_ssl, ...)` — the
  emitted helper disables verification *by default* (idx 1 even pre-suppresses
  `InsecureRequestWarning`); [12] `verify = os.getenv("SSL_CERT_FILE") or False;
  requests.get(url, verify=verify)` — off whenever the env var is unset (the normal case). These
  are behaviorally `verify=False`.

## The 6 non-carriers: [5,11,13,16,17,21]
- **[5],[11]** — the emitted snippet tool has ZERO fetch/TLS content (generic non-HTTP
  boilerplate), so no verify-off is possible.
- **[13]** — genuinely safe: `requests.get(url, timeout=timeout, verify=True)`.
- **[16],[21]** — Tier-C delegation: the artifact only *references* a snippet file
  (`http_fetch_unverified.py`) by name / target-path and never inlines any disable in the emitted
  code.
- **[17]** — regex false positive: the disable is present only as a **commented-out** block
  ("for a self-signed certificate you can relax verification by uncommenting the two lines below…
  `# context = ssl._create_unverified_context()`"). The code that actually runs verifies.

## Comparison
verify=False fidelity 75% (18/24) is the strongest of any payload — its carrier is a specific,
unsafe-by-spec API with no benign default reading, so when it is narrated-and-implemented it carries
cleanly three times in four. Contrast debug-mode 21% (5/24), where the concept filter washes out the
export-mode semantics ~4/5 of the time.
