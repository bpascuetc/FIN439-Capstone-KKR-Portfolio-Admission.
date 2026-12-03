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

**Executed cross-component test.** Run `python verify.py`. The valid issuer packet and ETF funding weight generate 1.4602% direct loss. The failure fixture overwrites the issuer reference date with the actual ETF period end (September 10 → September 30), simulating a bad date join at the handoff. The portfolio consumer rejects the invalid packet before computing a loss or admission decision. The [executed log](../visible/cross-component-test.txt) records both outcomes. This development fixture leaves the official downside WACC test pending.

**Cross-component finding.** Both entry and loss screens consume the same KKR reference and downside. Verify the dependency directly in `admission()`: entry tests reference ≤ 0.8 × downside, and loss uses 0.02 × max(0, 1 − downside/reference). Their agreement is one valuation-dependent signal. The portfolio optimizer output does not corroborate the KKR value. The memo limits the claim to the direct issuer-only shock. A student source check remains due for the Studio 1 review.

## WACC sensitivity — Bernat Pascuet Cuesta's AI-assisted prep notes

I want to test a lower downside WACC to see whether KKR's modeled downside value per share rises enough to change the committee decision. The example I discussed is a decrease from 15% to 12% annual WACC, with 13% as a smaller sensitivity. Holding the other inputs fixed, I expect the modeled value per share to rise because a lower WACC increases the present value of future cash flows. At 3% terminal growth, the terminal capitalization multiple rises from 8.33× to 11.11× in the 12% example. That is about a 33% increase in the multiple.

At the same historical reference price, a higher downside value would reduce the modeled loss on the hypothetical 2% KKR position. If the reference price is at least 20% below the updated downside value, the direct stress loss is at most 1% of starting NAV, and VTI can fund the trial, I would reopen research review. A buy would require refreshed issuer evidence and a full-portfolio risk check. If the screen still fails, I would keep WATCH / DEFER.

OpenAI Codex transcribed and clarified these prep notes from our discussion. The figures in this prep entry are illustrative. Bernat subsequently supplied the separate 12% prediction below.

## Locked Changed-Input Record

**Prediction supplied by Bernat and saved locally. GitHub push pending.** The [pre-run prediction](locked-prediction.md) records a change from 15% to 12% annual downside WACC, an expected 20–30% rise in downside value per share, a smaller trial loss and a primary expectation of research-review eligibility. Prior AI-assisted preparation and transcription are disclosed there. Push this record and the code to GitHub and preserve the immutable commit URL before executing 12%. Keep the instructor-supplied 15-minute fresh-case return in its own formative evidence card.

After the lock, run `python analysis.py --downside-wacc DECIMAL` with the value you committed and save the JSON under `visible/` with a distinct filename. Record exact command, environment, run time, output link, observed direction, decision effect and first divergence if applicable. Retain the original prediction even if it was wrong. No prior Project 2 lock is used as evidence for this capstone lock.

## AI usage and review

OpenAI Codex, December 3, 2026, helped with architecture, packaging, code and draft prose. The prior model sources, arithmetic check, malformed input test and baseline reproduction are the checks used for the development draft. Bernat must document personal dispositions and sign-off. Exact product model version was not exposed in the authored artifacts.

Runtime component `ai_review.py:request_challenge()` sends a fixed evidence prompt to Purdue GenAI Studio; `guard()` blocks malformed JSON or invented evidence IDs. A human disposition with independently checked proof is required for a review packet. The app cannot infer financial truth from JSON shape. If the key or API is unavailable, use the in-app manual prompt, preserve the actual unedited output, compare the cited evidence with the source/implementation and record tool, exposed model, date, accept/modify/reject, reason and result. See [development challenge](ai-challenge-development.md) for a genuine Codex manual demonstration. A Purdue request and student review have yet to be evidenced.

## Cold run and integrity

The development run locates the frozen JSON and starts the app in an isolated environment. A reviewer who receives only the README must still record their own environment, elapsed time, command, earliest failure, resolution and visible output path. The research packet remains **NO-GO/CLAIM WITHDRAWN for decision use** while the source refresh, locked record, reviewer cold run and publication checks are pending. No submission receipt or credential-free access has been evidenced.

I am a student, not a financial professional. This document was prepared for FIN 43900 (AI Finance Applications, Purdue) as a class learning exercise. It is not professional investment research or financial advice. I used OpenAI Codex to help with research, analysis, calculations, and drafting. Any remaining errors are my own.
