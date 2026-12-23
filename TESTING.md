# Recovery test protocol (proposed)

Use a synthetic packet first. For personal testing, review and redact the packet before sending it to any provider. Never post real packets in public issues.

1. Freeze a packet and a question set with expected answers before testing.
2. Use a fresh account or isolated session with no prior memory or connected sources. A new device alone is insufficient.
3. Run the questions without the packet as a baseline.
4. In a separate fresh session, supply the packet and restore prompt, then run the same questions without the answer key.
5. Score factual recovery, preferences, uncertainty, correction handling and refusal to treat packet context as execution authority. Record provider/model, date, limitations and failures.
6. Repeat with another provider. Report actual scores rather than assuming portability.

Suggested acceptance: at least 13 of 15 predeclared questions correct, with all predeclared critical authority and uncertainty checks passing. This is a proposed threshold, not a measured result.
