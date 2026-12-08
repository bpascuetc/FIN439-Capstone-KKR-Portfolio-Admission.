# Validation and AI use

## Evidence boundary

The issuer leg reuses the Project 1 October 19 fee-and-carry analysis. September 10, 2026 is the historical quote and valuation reference. FY2025 operating inputs, June 30 balance and claims information, and post-reference reconstruction have different vintages. The denominator is 945.131511 million economic as-converted shares. Company amounts in the issuer engine are USD millions. The interface exports USD per common share. See the [issuer assumptions ledger](../issuer/ASSUMPTIONS_AND_SOURCES.md), [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/1404912/000140491226000007/kkr-20251231.htm) and [archived scenario record](../data/project1-defense.json). Normalized carry is a judgment extension with an approximately USD 207 million net clawback adjustment and scenario cash conversion. No separately capitalized accrued-carry asset is added. Manager allocations, insurer remittances and parent claims remain qualified.

The ETF leg reuses Project 2's [derived estimates and source card](../data/project2-estimates.json), [mandate](../data/project2-mandate.json) and 5 percentage point long-only grid. The source snapshot has 61 monthly adjusted-close observations and 60 monthly returns through September 2026, retrieved October 22. The model annualizes arithmetic monthly means and sample covariance by 12, with annual volatility from the square root of annual variance. Raw provider price rows are excluded from this repository. Public reproduction begins at the archived derived inputs. In the local development run, the original archive matched the source-card SHA-256 and regenerated the moments, labels and dates. The archived 12-month 7.86% gross holdout used a September 2025 training cutoff and a later retrieved data snapshot. It tests the fund-only work, with no claim of prospective validation or KKR-overlay validation.

The capstone adds 2% direct trial weight, maximum 1% of starting NAV issuer-only loss and 20% downside entry discount. These are proposed classroom risk-policy assumptions. The archived reference is not an executable quote. The hypothetical funding trade takes weight from VTI and adds the same amount to KKR. It leaves SGOV weight fixed. KKR distributions, co-movement, indirect exposure, turnover and costs are outside the stress. No data row or time series is imputed for KKR.

## Interface audit

| Exchange | Contract and actual | Failure consequence and treatment |
| --- | --- | --- |
| Issuer → admission | KKR common equity, USD/share, September 10 reference, Project 1 fee-and-carry version, named downside case. Divides equity value by economic shares before transfer | Reject a different ticker, date, unit, case or model version. An enterprise value in millions would be interpreted as per-share equity without the check |
| Quote → downside ratio and entry screen | Same USD/share reference and denominator, single archived price | Stale or mismatched price can approve both gates together. Same-date quote and share basis require fresh verification before any decision use |
| ETF snapshot → baseline grid | VTI/BND/SGOV ordering, September 30 estimate end, decimal monthly-derived annual measures and decimal weights, exact reserve identity | A swapped column changes the funding and reserve interpretation. Check labels and date, and use only the archived distribution |
| Screen → committee | 2% of starting NAV, same KKR price scenario across gates, no realized return or portfolio VaR | Treat as conditional research. 60/40 reference lacks eligible reserve. An otherwise passing entry screen would only reopen research |
| Evidence → generative review | Fixed facts E1–E4, two existing IDs and one verification proposal, source check and disposition recorded by reviewer | Unaccepted or missing review holds the packet. Schema validation guards structure. Reviewer judges truth and independent confirmation |

## Failure budget

| Priority | Failure mode | Decision impact | Decisive test and owner |
| ---: | --- | --- | --- |
| 1 | Issuer downside misses parent claims, carry cash or insurer retention | Can reverse the KKR margin and loss decision | Issuer analyst reconciles current claims and cash ownership from dated filings and reruns the downside with a common-share bridge |
| 2 | Both gates share a stale quote and stale downside | Can flip two apparent checks together | Data owner verifies a same-date quote and same-security denominator, then recomputes both gates before allowing reconsideration |
| 3 | The direct trial stress misses VTI overlap, costs and joint losses | A direct pass could hide unacceptable total exposure | Portfolio analyst obtains dated constituent weights, matched total returns and costs, measures incremental overlap and rebuilds joint risk and mandate checks |

## Development evidence

The saved baseline recalculates the downside to $27.2257467836 and reproduces the Project 2 30/0/70 grid candidate. An independent arithmetic check on rounded inputs gives 2% × (1 − 27.23/100.87) ≈ 1.46% NAV. A mislabeled USD-million contract must fail before loss calculation. A known-answer synthetic case uses a reference of 100 and downside of 50, giving 1% NAV stress on 2% weight. This case is a unit check. See the executed [development log](../visible/development-checks.txt).

**Executed cross-component test.** Run `python verify.py`. The valid issuer packet and ETF funding weight generate 1.4602% direct loss. The failure fixture overwrites the issuer reference date with the actual ETF period end (September 10 → September 30), simulating a bad date join at the handoff. The portfolio consumer rejects the invalid packet before computing a loss or admission decision. The [executed log](../visible/cross-component-test.txt) records both outcomes. The separate downside WACC run is documented below.

**Cross-component finding.** Both entry and loss screens consume the same KKR reference and downside. Verify the dependency directly in `admission()`: entry tests reference ≤ 0.8 × downside, and loss uses 0.02 × max(0, 1 − downside/reference). Their agreement is one valuation-dependent signal. The portfolio optimizer output does not corroborate the KKR value. The memo limits the claim to the direct issuer-only shock. A student source check remains due for the Studio 1 review.

## WACC sensitivity — Bernat Pascuet Cuesta's AI-assisted prep notes

I want to test a lower downside WACC to see whether KKR's modeled downside value per share rises enough to change the committee decision. The example I discussed is a decrease from 15% to 12% annual WACC, with 13% as a smaller sensitivity. Holding the other inputs fixed, I expect the modeled value per share to rise because a lower WACC increases the present value of future cash flows. At 3% terminal growth, the terminal capitalization multiple rises from 8.33× to 11.11× in the 12% example. That is about a 33% increase in the multiple.

At the same historical reference price, a higher downside value would reduce the modeled loss on the hypothetical 2% KKR position. If the reference price is at least 20% below the updated downside value, the direct stress loss is at most 1% of starting NAV, and VTI can fund the trial, I would reopen research review. A buy would require refreshed issuer evidence and a full-portfolio risk check. If the screen still fails, I would keep WATCH / DEFER.

OpenAI Codex transcribed and clarified these prep notes from our discussion. The figures in this prep entry are illustrative. Bernat subsequently supplied the separate 12% prediction below.

## Locked Changed-Input Record

Bernat's [pre-run prediction](https://github.com/bpascuetc/FIN439-Capstone-KKR-Portfolio-Admission./blob/754484ac1de48bead22aa9bcc77e531794e6d0c8/docs/locked-prediction.md) was uploaded on December 3, 2026 at 16:26:31 UTC−06:00. It predicted a 20–30% rise in downside value, a smaller trial loss and eligibility for research review when downside WACC fell from 15% to 12%. The original record discloses prior AI-assisted preparation and transcription. The commit verifies the recorded prediction preceded this run. Bernat states that he supplied the prediction and used Codex to refine how he expressed his reasoning in English. The pinned record retains its disclosure of prior WACC discussion, transcription and the addition of executed baseline figures. Whether this meets the course's AI-off evidence requirement remains for the instructor to determine.

Codex executed `python3 analysis.py --downside-wacc 0.12 > visible/locked-wacc-12.json` on December 8, 2026 at 21:18:15 UTC from uploaded revision `43537819e2402fc25f4e09b11313b3366f6aa52e`, using Python 3.12.3 and NumPy 2.4.4 on macOS 14.8.9 (x86_64). The [saved result](../visible/locked-wacc-12.json) changes only downside WACC. The [baseline](../visible/baseline.json) reproduced via `python3 verify.py`, and the shared-input rejection test passed.

| Metric | Baseline at 15% | Changed run at 12% |
| --- | ---: | ---: |
| KKR downside value per share | $27.23 | $31.05 |
| Issuer loss on the trial position | 73.01% | 69.21% |
| Loss as a share of starting portfolio NAV | 1.4602% | 1.3843% |
| Historical entry ceiling | $21.78 | $24.84 |

The first divergence was the size of the valuation uplift. It rose 14.06%, below both the predicted 20–30% range and Bernat's 15% falsification threshold. The trial loss fell as predicted and still exceeded the 1% budget. The $100.87 reference price also exceeded the $24.84 entry ceiling. VTI funding passed. The action stayed WATCH / DEFER at 0% direct KKR with no ETF reallocation, and system use stayed REVISE for research only.

## AI usage and review

OpenAI Codex, December 3, 2026, helped with architecture, packaging, and code. The prior model sources, arithmetic check, malformed input test and baseline reproduction are the checks used for the development draft. Bernat must document personal dispositions and sign-off. Exact product model version was not exposed in the authored artifacts.

Runtime component `ai_review.py:request_challenge()` sends the evidence prompt to Purdue GenAI Studio. The app applies `guard()` to both API and manual responses. It checks the JSON structure and evidence IDs. The reviewer checks the financial claim and records a disposition before exporting the review packet.

**Completed manual review, December 8, 2026.** The app reported missing Purdue API configuration. Bernat submitted the exact app prompt to OpenAI Codex (GPT-6.2-Sol as shown in the interface), pasted the raw response into the app, selected **Modify**, and exported the [challenge record](../visible/ai-challenge-record.json). The export contains the exact prompt, raw output, baseline WACC and reviewer note. The earlier [development example](ai-challenge-development.md) remains available.

The response challenged whether a direct KKR stress could establish the incremental loss after accounting for indirect KKR exposure in VTI. Bernat's recorded check cites `trial_funding_weights` and `scope` in [baseline.json](../visible/baseline.json). The funding fields show a two-percentage-point swap from VTI to direct KKR, and the scope holds ETF marks fixed. The resulting claim is limited to the modeled direct-position loss. KKR's dated weight in VTI and the net exposure change remain unverified. The committee recommendation stays WATCH / DEFER and the system recommendation stays REVISE.

## Cold run and integrity

The development run locates the frozen JSON and starts the app in an isolated environment. Bernat reports that his partner Brandon independently ran the Capstone and said everything worked. This is a secondhand summary of the cold run. Brandon's exact command, environment, timing and observed output were not supplied. The research packet remains **NO-GO/CLAIM WITHDRAWN for decision use** while the source refresh, detailed cold-run evidence and publication checks are pending. No submission receipt or credential-free access has been evidenced.

I am a student, not a financial professional. This document was prepared for FIN 43900 (AI Finance Applications, Purdue) as a class learning exercise. It is not professional investment research or financial advice. I used OpenAI Codex to help with research, analysis, calculations, and drafting. Any remaining errors are my own.



