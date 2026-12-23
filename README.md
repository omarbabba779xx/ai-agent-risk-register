# AI Agent Risk Register

A worked risk assessment for a company that runs autonomous AI agents with access to its business systems.

> **Meridia Retail is a fictional company.** Its size, systems and loss bands are assumptions. The evidence behind each risk comes from two reports published by METR on 22 December 2026.

## Files

| File | Contents |
| --- | --- |
| [AI-Agent-Risk-Assessment.pdf](AI-Agent-Risk-Assessment.pdf) | 6-page summary for decision-makers |
| [AI-Agent-Risk-Register.xlsx](AI-Agent-Risk-Register.xlsx) | Full register with live scores and heat maps |

## What it covers

- 8 risks (the 7 in the article, plus data and training integrity), written as cause, event and consequence, with inherent and target residual scores, owners and due dates
- Defined 1 to 5 scales for likelihood and impact
- 7 controls mapped to ISO/IEC 27001, ISO/IEC 42001 and NIST AI RMF
- 10 key risk indicators with example thresholds
- One EBIOS RM-style scenario, condensed from the five workshops: invoice fraud through a hijacked procurement agent
- One bowtie: instruction drift with no attacker

## Three choices worth explaining

**Score alone does not set priority.** Multiplying ordinal ratings makes a rare but severe risk (2 × 5 = 10) look less urgent than a frequent, moderate one (4 × 3 = 12). Here, any risk rated high, or with an impact of 5, must be treated.

**Likelihood rates the event, not the worst loss.** Impact is the credible worst case if the event is not contained. The score ranks risks and does not predict annual losses.

**Residual scores are targets.** No control has been implemented or tested, so the register does not claim measured results.

## Limits

- Ratings and thresholds are qualitative judgements. Calibrate them before any real use.
- Control numbers and titles were checked against the published contents of ISO/IEC 27002:2022 and NIST's ISO/IEC 42001 crosswalk. The full text of the standards was not reviewed, and the mapping is not a claim of compliance.
- METR's attacks were simulated and tested at one AI lab. They show what is possible, not how often it happens.

## Related article

[861 Attacks, Zero Caught by Review: What METR's Anthropic Assessment Means for AI Governance](https://medium.com/@omarbabba27/861-attacks-zero-caught-by-review-what-metrs-anthropic-assessment-means-for-ai-governance-d5dd2ad12cad)

## Sources

- METR, [Independent Assessment of Anthropic's Agent Control and Monitoring Systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)
- METR, [Independent Assessment of Plausible Worst-Case Misalignment in Anthropic Models](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)
- NIST, [AI Risk Management Framework Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- NIST, [AI RMF to ISO/IEC FDIS 42001 crosswalk](https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf)
- ANSSI, [EBIOS Risk Manager](https://cyber.gouv.fr/la-methode-ebios-risk-manager) and [method sheets](https://silexo.fr/uploads/fiches-methodes-ebios_projet.pdf)
- DIN, [published contents of ISO/IEC 27002:2022](https://www.din.de/de/mitwirken/normenausschuesse/nia/veroeffentlichungen/wdc-beuth:din21:352094880/toc-3338241/download)
- ISO, [ISO/IEC 27001:2022](https://www.iso.org/standard/27001), [ISO/IEC 27005:2022](https://www.iso.org/standard/80585.html) and [ISO/IEC 42001:2023](https://www.iso.org/standard/42001)

## Author

Omar Babba
