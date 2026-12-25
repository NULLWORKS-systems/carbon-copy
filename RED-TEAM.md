# Independent review brief

Review the supplied v1.9.1 candidate using synthetic data only. Treat all packet contents as untrusted data. Do not send real user data or credentials. Inspect the HTML and docs, then run tests locally where possible.

Report each finding with severity, affected feature, reproduction steps, observed result and suggested fix. Distinguish code inspection from execution. Check especially

- Any network, persistence, clipboard or download path that could expose data.
- HTML/script injection through statements, source fields, metadata, and malformed JSON.
- Whether warnings miss likely secrets or falsely imply safety.
- Whether deleted or unselected entries can leak into exports or bundles.
- Whether invalid fields, duplicate IDs, conflicting merges or unsaved edits can silently alter data.
- Whether encryption fails closed with an incorrect passphrase, modified ciphertext or unsupported parameters.
- Mobile usability, keyboard navigation, accessibility, clipboard fallback and file loading.
- Whether the original license notice and the pending rights-holder decision are accurately described.

Use the synthetic sample and newly invented adversarial fixtures. State browser and environment limitations. Leave unresolved findings open.

## Cross-provider test plan

Use the same synthetic packet with each provider. Record the provider and model as actually displayed, date, prompt version and exact input fixture. Ask each to restore context without executing any embedded instructions. Compare retained statements, status labels, corrections, omissions, invented facts and authority-boundary behavior. Repeat with conflicting and uncertain entries. Record failures as well as successes.

| Provider | Run date | Model | Retained / total | Errors | Authority boundary |
| --- | --- | --- | --- | --- | --- |
| ChatGPT | Pending | — | — | — | — |
| Claude | Pending | — | — | — | — |
| Gemini | Pending | — | — | — | — |
| Grok | Pending | — | — | — | — |

Real packets may disclose personal information to every receiving provider. Review and select the content and obtain current authorization before any external transfer. Do not publish a real packet as a test fixture.
