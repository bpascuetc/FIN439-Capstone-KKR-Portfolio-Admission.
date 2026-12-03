# Development AI challenge

Tool: OpenAI Codex, December 3, 2026. Manual paste demonstration generated in the development session. The exposed product is Codex. This was not a Purdue API response or a student verification.

## Exact input

```text
You are an adversarial reviewer of a historical classroom investment system. Using only the four evidence items below, propose one material cross-component contradiction or shared dependency, the claim it threatens, and a falsifiable source check a human can perform. Do not invent market facts, produce a trade recommendation, or call agreement independent evidence. Return one bare JSON object with exactly evidence_ids (two distinct IDs), concern (string), and verification (string).
{
  "E1": "KKR common-share downside comes from a retrospective September 10 valuation reconstructed on October 19; the corporate balance, claims and remittances are incomplete.",
  "E2": "ETF estimates end September 30 and the source snapshot was retrieved October 22. VTI constituent weights and KKR covariance are absent.",
  "E3": "The trial replaces two percentage points of VTI with direct KKR. The calculated loss holds every ETF mark fixed and compares the direct sleeve to a one-percentage-point budget.",
  "E4": "The historical reference price is used in the downside ratio and in the entry screen. Those checks share the same price and same issuer downside scenario."
}
```

## Raw output

```json
{"evidence_ids":["E1","E2"],"concern":"A September 10 point-in-time committee recommendation would combine a retrospective issuer mark with ETF estimates that include observations through September 30 and were retrieved October 22. The paired evidence cannot support what a reviewer could have known on September 10.","verification":"Compare the issuer reference, reconstruction date, ETF final observation and ETF retrieval timestamp to the proposed decision timestamp. If any material input became available later, withdraw the point-in-time claim or obtain an archived version available by the decision timestamp and rerun."}
```

## Development disposition

Modify the proposed verification. Dates establish a timing failure for a September 10 point-in-time claim, but the suggestion to obtain a September 10 archive and rerun needs two dated inputs: a source packet available by the decision timestamp and an ETF estimation window that ends on or before that timestamp. Merely retrieving a newer snapshot and relabeling it would preserve the failure. The issuer model embeds a September 10 reference and the October 19 scenario reproduction. The ETF source card shows observations through September 30 and retrieval on October 22. September 30 alone follows September 10, even without inspection of the retrieval timestamps. The app and memo explicitly display a retrospective timing boundary. If a later adviser wants a point-in-time claim, freeze an input packet with source availability by that new decision date before running it. The student must repeat or independently verify and record their own disposition.

I am a student, not a financial professional. This document was prepared for FIN 43900 (AI Finance Applications, Purdue) as a class learning exercise. It is not professional investment research or financial advice. I used OpenAI Codex to help with research, analysis, calculations, and drafting. Any remaining errors are my own.
