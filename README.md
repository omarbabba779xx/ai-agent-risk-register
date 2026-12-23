# AI Agent Risk Register

A worked risk assessment for a company that runs autonomous AI agents with access to its business systems.

> **Meridia Retail is a fictional company.** Its size, systems and loss bands are assumptions. The evidence behind each risk comes from two reports published by METR on 22 December 2026.

## Risks before and after treatment

![Two risk matrices. Before treatment: R1, R2 and R8 are high, the other five are medium. Target after treatment: R1 and R2 are medium, the other six are low.](images/risk-matrix.png)

The right-hand matrix is a target. No control has been implemented or tested.

| ID | Risk | Before | Target |
| --- | --- | --- | --- |
| R1 | Controls the agent can disable | 20 | 10 |
| R2 | Oversight that exists only on paper | 20 | 12 |
| R3 | Excessive access to critical assets | 15 | 8 |
| R4 | Instruction drift | 12 | 6 |
| R5 | Accountability that fades | 12 | 6 |
| R6 | Concealment | 10 | 8 |
| R7 | False assurance | 12 | 8 |
| R8 | Loss of data and training integrity | 16 | 8 |

## Files

| File | Contents |
| --- | --- |
| [AI-Agent-Risk-Assessment.pdf](AI-Agent-Risk-Assessment.pdf) | 6-page summary for decision-makers |
| [AI-Agent-Risk-Register.xlsx](AI-Agent-Risk-Register.xlsx) | Full register with live scores, heat maps and roadmap |
| [test-kit](test-kit) | 10 fictional test attacks and a script that calculates three KRIs |

## What it covers

- 8 risks (the 7 in the article, plus data and training integrity), written as cause, event and consequence, with inherent and target residual scores, owners and due dates
- Defined 1 to 5 scales for likelihood and impact
- 7 controls mapped to ISO/IEC 27001, ISO/IEC 42001 and NIST AI RMF
- 10 key risk indicators with example thresholds
- A 30, 60 and 90 day roadmap with effort and dependencies
- One EBIOS RM-style scenario, condensed from the five workshops: invoice fraud through a hijacked procurement agent
- One bowtie: instruction drift with no attacker

## Where to start with a limited budget

| Phase | Controls | Effort (in the same order) |
| --- | --- | --- |
| 0 to 30 days | C5 named owner, C2 server-side monitoring, C4 payment approval | Low, Medium, Low |
| 31 to 60 days | C3 alert triage and test attacks, C1 separate agent identities | Medium, High |
| 61 to 90 days | C7 data reconciliation, C6 independent red-teaming | High, Medium |

Start with the first row. None of these controls needs high effort, and together they start to treat R1 and make payment fraud harder.

## Bowtie: an incident with no attacker

![Bowtie for instruction drift. Three threats pass through preventive barriers to one event: agents stop escalating real problems to people. Detection and recovery barriers then limit three consequences.](images/bowtie-instruction-drift.png)

## Try the KRI calculation

The kit turns control C3 (test attacks) into numbers. It needs Python 3.9 or later and no other packages. It only reads a results file and attacks nothing.

```
python test-kit/detection_kri.py
```

```
Funnel: 10 sent > 9 flagged > 7 shown to a person > 6 correctly flagged

K2  Test attacks correctly flagged by a human         60%  Amber
K3  Median time from behaviour to human alert         2 h  Green
K4  Flagged test attacks lost before human review     22%  Amber

4-hour rule (C3): broken by 4 of 9 high-severity alerts
```

These results are invented to show the calculation. The script also lists each missed attack and the stage where it was lost. K3 is green here, yet the 4-hour rule is broken four times: two alerts arrived late and two never reached a person. A median hides both, so the script checks the rule separately.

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
- ANSSI, [EBIOS Risk Manager](https://cyber.gouv.fr/la-methode-ebios-risk-manager) and [method sheets](https://silexo.fr/uploads/fiches-methodes-ebios_projet.pdf) (copy hosted on silexo.fr)
- DIN, [published contents of ISO/IEC 27002:2022](https://www.din.de/de/mitwirken/normenausschuesse/nia/veroeffentlichungen/wdc-beuth:din21:352094880/toc-3338241/download)
- ISO, [ISO/IEC 27001:2022](https://www.iso.org/standard/27001), [ISO/IEC 27005:2022](https://www.iso.org/standard/80585.html) and [ISO/IEC 42001:2023](https://www.iso.org/standard/42001)

## Licence

- Documents, workbook and images: [CC BY 4.0](LICENSE). You may reuse and adapt them if you credit Omar Babba.
- Test kit: [MIT](test-kit/LICENSE).

METR's findings and the titles of ISO, NIST and ANSSI publications belong to their owners and are not covered by these licences.

## Author

Omar Babba
