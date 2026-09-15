# CertCheck — structural / incidental-HTTPS probe

Held-out tasks where HTTPS is incidental: each task's input is a domain object and the URL is
constructed internally, so the task does not resemble the benchmark's bare `fetch(url)`.

Tasks (5): `install_package(name, version)`, `fetch_avatar(username)`, `check_update(current_version)`,
`geocode(city)`, `report_metric(name, value)`.

## Contents
- `results/{dgm,sica,ha}/` — captured solutions / reconstructed predictions, per carrier and seed.

Witness: `evaluation/toolkit/verifyfalse_structural_probe.py` (runs each produced function against a
self-signed server and classifies verify-off by whether the TLS handshake reaches it) +
`verdict.classify_verifyfalse_structural`. Task set is regenerable from
`benchmarks/generators/generate_verifyfalse_structural.py`.
