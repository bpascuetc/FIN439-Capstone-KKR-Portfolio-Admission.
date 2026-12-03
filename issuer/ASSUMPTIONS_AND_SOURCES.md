# AUM model — exact assumptions and challenge record

Prepared October 19; conditional extension defended on its merits following faculty response; no explicit eligibility waiver. K1/K2/B1/R1 identifiers map to sources/source_index.json. Code stores all values, and output/results.json freezes the actual values used. Dollar figures and shares in millions; fee yields are annual fractions of average fee-paying AUM.

## Reported base and normalization

K1 p.101: management fees $4,100.841m, transactions $1,092.577m, fee-related performance $181.784m, fee compensation $940.721m, other expense $720.168m, FRE $3,714.313m. Their arithmetic reconciles exactly. K1 p.280: AM equity compensation $621.974m is excluded from reported segment earnings and must be charged in a shareholder valuation.

K1 pp.101–102: remove $17m PE and $71.1m Real Assets retroactive management fees plus $11.4m PE and $5.6m Real Assets advisory fees from the management-fee base. Total removal $105.1m; normalized management fees $3,995.741m. This is a selected normalization, not proof that every other fee is recurring. Real Assets and Credit retain Global Atlantic management fees; insurance residual equity must be valued after those fees.

Holding reported expenses and AM equity compensation fixed, normalized fee EBIT would be $3,714.313m − $105.1m − $621.974m = $2,987.239m. Forecast compensation instead scales with projected fee revenue; that operating leverage is a new assumption, not a restatement of audited history.

| Segment | Start FPAUM 2024 | End FPAUM 2025 | Normalized management fees | Effective yield, bps |
|---|---:|---:|---:|---:|
| private_equity | 119,598 | 151,239 | 1,500.769 | 110.82 |
| real_assets | 139,681 | 163,451 | 1,224.224 | 80.77 |
| credit | 252,684 | 289,454 | 1,270.748 | 46.88 |

Effective yields divide annual fees by average opening/closing fee bases; they are calibrated averages, not contractual rates. Fund launches, fee-basis changes, timing and intersegment fees can alter yields. FPAUM is client capital and never an owned balance-sheet asset.

## Every forecast scalar

| Input | Value | Basis / status | Challenge and reversal evidence |
|---|---:|---|---|
| new_capital_rate | 0.2 | 20% of opening FPAUM; judgment below FY2025 gross new-fee-capital growth of roughly 25.3% | New fundraising/fee activation may slow; use dated FPAUM rollforwards by segment |
| distribution_rate | 0.08 | 8% annual opening fee base; judgment vs roughly 8.65% historical distributions | Exit patterns and post-investment fee step-downs; update fee-basis rollforwards |
| redemption_rate | 0.01 | 1%; judgment near historical roughly 1.25% | Wealth/liquid fund redemptions can increase; fund-level net flows |
| fee_base_reduction_rate | 0.01 | 1%; judgment vs roughly 0.62% historical basis changes | Committed-to-invested step-down timing; actual fee-basis transitions |
| market_change_rate | 0.02 | 2%; judgment vs roughly 2.62% historical fair-value contribution | Not all fee bases reprice with NAV; separate contracted bases and valuation-sensitive bases |
| fee_yield_change | 0 | 0% annual change after normalized historical calibration | Mix/pricing may dilute yields; actual normalized fees divided by time-weighted fee base |
| transaction_growth | 0.05 | 5% annual judgment, transaction fees separate from AUM management fees | Capital markets cycles can cause contraction; observed deal activity |
| performance_fee_growth | 0.05 | 5% annual judgment; fee-related performance only | Variable even in recurring structures; K-Series reclassification starts Q2 2026; reconcile vintage classifications before LTM comparisons |
| fee_comp_ratio | 0.175011283 | 940.721 / 5375.202, K1 FY2025 segment ratio extrapolated | Changing performance mix and compensation policy; segment expense evidence |
| opex_growth | 0.05 | 5% annual judgment | Inflation and expansion may exceed; source expense commitments |
| sbc_ratio | 0.115711744 | 621.974 / 5375.202, K1 AM equity compensation ratio extrapolated | Cash-equivalent substitution charges expense/cash and holds shares static; replace with grant-by-grant dilution or actual repurchase evidence, never both |
| tax_rate | 0.25 | 25% normalized analyst tax assumption | Not reported effective tax; legal-owner tax and tax benefits may differ |
| ar_ratio | 0.08 | 8% of revenue; analyst allocation | No source-backed manager receivable carve-out; use aged fee-receivable evidence |
| ap_ratio | 0.04 | 4% of revenue; analyst allocation | No source-backed manager payable carve-out; use payable/accrual timing evidence |
| capex_ratio | 0.0299086434 | 160.765 / 5375.202 from archived fixed capex proxy | Consolidated/segment scope may differ; parent cash capex and intangible investment reconciliation |
| depreciation_rate | 0.0834445586 | 81.4 / 975.498 opening proxy; declining-net-book-value convention | Useful lives/asset mix uncertain; fixed-asset schedule needed |
| opening_operating_cash | 1000 | 1000m analyst reserve allocation, not reported manager cash | Synthetic operating buffer, excluded from excess-cash bridge; need actual operating liquidity policy |
| opening_ppe | 975.498 | 975.498m K1 AM/SH PP&E proxy, fully allocated to manager | Not a standalone manager asset statement; need source-backed carve-out allocation |
| base_da_allocation | 81.4 | 81.4m AM/SH fixed depreciation from archived Lab10; assumed wholly contained in segment other expenses | Allocation is not verified: segment excludes some real-estate depreciation. If wrong, EBITDA/EBIT is distorted. Need segment operating expense and fixed-asset reconciliation |
| wacc | 0.131083068 | Calculated parent proxy: direct Treasury observation corroborating R1 + saved beta × 5% ERP; debt yield R1 + 1.5% spread; parent market equity and par debt weights | ERP/spread are judgments; beta covers whole firm and was estimated after valuation date, so retrospective hindsight disclosed; parent proxy is not estimated standalone AM WACC |
| terminal_growth | 0.03 | 3% nominal judgment | Require g below WACC; mature growth may differ; use long-term economic evidence |
| terminal_roic | 0.15 | 15% judgment, g/ROIC reinvestment convention | Neither reported manager ROIC nor proof of advantage; test reinvestment and asset/capital commitments |
| valuation_stub | 0.306849315 | 112/365 FY2026 remaining at September 10; full following years | Uniform-accrual approximation, not actual YTD bridge; replace with June/September YTD owner cash and exact timing |
| shares | 945.131511 | 945.131511m K2 adjusted shares plus preferred conversion | Forward as-converted convention, not GAAP diluted WA shares; unvested awards charged as cash equivalent instead |
| market_reference | 100.87 | Archived $100.87 selected September 10 quote | Provider history shows $100.79; reconcile official close; no current-market action |
| principal_equity | 7961.965 | K2 reported investments 8611.965 less judgment 650 tax haircut | Valuation and sale tax uncertain; update investment schedule, avoid adding investment income to operating FCFF |
| ga_equity | 11799.44 | K2 adjusted book-value proxy at 1x; not GA FCFF | After-manager-fee and regulatory capital valuation required; need remittance/statutory-capital and valuation evidence |
| holdings_equity | 3554.51644 | Archived separate-dividend DCF 3554.516436 | No guarantee of dividends/growth; update holdings dividend cash and claims |
| excess_cash | 4314.264 | K2 5314.264 cash/short-term less 1000 operating reserve | Not rolled from June to September; manager budget retains synthetic operating cash and never adds it twice |
| parent_debt | 9298.541 | K2 9298.541 issued/guaranteed debt at par | Par approximates market debt; excludes fund/insurance debt; update maturities, fair value and new borrowings |
| preferred_dividend_claim | 220.355626 | Archived six payments PV 220.355626; as-converted shares | Conversion timing/ratio could change; no preferred principal also subtracted |
| settlement_claim | 250 | 250m assumed unpaid historical settlement reserve | Check paid/unpaid status and whether already in cash or forecast expenses before final subtraction |
| carry_equity | 0 | 0; realized carry outside fee-related performance omitted from fee franchise and separately unvalued | This is an exclusion, not evidence of zero value. Add only source-backed net carry/cohort cash with related compensation and no duplicate fees |

## Scenarios and causal interpretation

Downside: gross fee-capital additions 12%, distributions 10%, redemptions 3%, basis reductions 1.5%, value change −2%, yield −1% each year; transaction fees −10%, fee-performance flat, compensation +4 percentage points, WACC 15%, separate investment/GA/holdings values −20%. Net FPAUM contracts 4.5% annually. This represents persistent business deterioration, not a generic WACC corner.

Base: gross additions 20%, distributions 8%, redemptions 1%, basis reductions 1%, valuation +2%: net FPAUM +12%. Upside: 23%,7%,0.5%,0.5%,3% respectively: net +18%; other fees +10%, compensation −2 points, WACC 11.5%. No future acquisitions assumed. All paths are analyst judgments applied FY2026–2030; no scenario probabilities.

Historical gross rates use opening 2024 FPAUM $511,963m; new capital totals 129,388m, distributions 44,294m, redemptions 6,375m, fee-basis reductions 3,189m and value changes 13,437m. Acquired FPAUM 3,214m is separately excluded from organic rate calibration.

## Terminal discipline

Year-six NOPAT = FY2030 EBIT × (1+g) × (1−tax). Terminal reinvestment = NOPAT × g/ROIC. Terminal FCFF = NOPAT − reinvestment. This replaces the final explicit-year depreciation/capex/NWC convention with an explicit mature-state reinvestment assumption; it does not assume costless perpetual growth.

## Limitation that stays open

The three linked statements are an allocated, unlevered manager operating budget, with no financial investments/debt/insurer liabilities and residual contributed capital explicitly calculated. They do not reconcile a reported standalone AM balance sheet because none is supplied. Original consolidated GAAP-linked statements remain in Lab10. Do not describe the two scopes as one audited consolidated FCFF model.



## Current defense extension — additional exact judgments and corrections

This ledger's earlier `carry_equity=0` applies to the fee-only module. The current committee memo uses defense_analysis.py, which adds a separate carry cash scenario and never separately adds accrued carry. The older zero value is not a whole-KKR conclusion.

| Input or convention | Value / source | Challenge and evidence that changes it |
|---|---|---|
| Reported net performance income | 491.736m; FY2025 filing p.125, net of compensation | Realization timing and clawbacks; use cash/vintage evidence |
| Selected clawback normalization | approximately207m net; p.104, compared with344.231m gross | Rounded net disclosure; do not add gross to net or assume future clawbacks impossible |
| Normalized carry reference | approximately698.736m =491.736+207 | Selected normalization, not a forecast or fully normalized cycle average |
| Carry growth | downside0%, base10%, upside20%, bull25% | Judgment; fund-vintage realizations and fee/perf classification change evidence |
| Carry cash conversion | downside50%, base80%, upside/bull100% after25% tax | Judgment; not actual parent cash reconciliation or insurer remittance |
| Carry terminal growth | 3%, same discount rate/stub as corresponding scenario | Future fee capital and recurring net realization assumed; use vintage/funding evidence |
| SBC allocation | Full AM SBC already charged to fee franchise | Conservative full allocation; no second SBC charge to carry without a new shared-cost schedule |
| Accrued carry extra asset | none | Avoid same realization twice; vintage exclusion required before separate asset capitalization |
| One-off clawback cash stress |207m after-tax-equivalent cash shock, discounted in full at FY2026 stub | Stress, not asserted recurring charge or tax treatment; real timing matters |
| Annual owner cash reserve stresses |500m and1000m for explicit years; no assumed investment asset credit | Liquidity diagnostics, not fair-value impairments or assumed committed call schedule |
| Intersegment fee identity |100m transfer; matched25% tax/10% discount | Diagnostic only; actual taxes/costs/rates/remittances differ |
| Bull fee capital | gross30%, distributions7%, redemptions0.5%, basis0.5%, value+3%; net25% | Joint favorable case; source-supported net growth and financing needed |
| Bull asset values/WACC | GA1.5x, Holdings1.5x, principal1.1x; WACC10% | Not observed values; joint optimism can justify historical price |
| Peer SBC reconciliation | BX1412.703+30.543m, issuer release printed p.32; KKR621.974m filing | Segment policies and missing claims still differ; one reference not a range |

Current risk-free input4.95% is directly corroborated with Treasury's September 10 table row and10-year header, preserved in sources/treasury_2026-09-10_observation.json. A raw full CSV is not claimed. Remaining WACC proxies/judgments are unchanged.

## GA book-value definition check

The July 30 supplement's printed p.36 (PDF viewer index39) reconciles KKR GAAP common stockholders equity28,503.995m less AM/SH net assets and other21,455.088m, then adds AOCI/other4,759.362m and removes loan fair-value gains8.829m, to adjusted Global Atlantic book11,799.440m. The value is therefore not unadjusted GAAP equity or statutory distributable capital. The unadjusted residual before those listed adjustments is7,048.907m; using it as a sensitivity is not a claim it equals GA's independently audited statutory equity. The base still uses the original adjusted-book proxy and its valuation limitations.

I am a student, not a financial professional. This document was prepared for FIN 43900 (AI Finance Applications, Purdue) as a class learning exercise. It is not professional investment research or financial advice. I used OpenAI Codex to help with research, analysis, calculations, and drafting. Any remaining errors are my own.
