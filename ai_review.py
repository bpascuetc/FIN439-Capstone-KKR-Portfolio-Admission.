"""Generate one evidence challenge and keep it outside the numerical decision."""
import json
import os
from urllib.error import URLError
from urllib.request import Request, urlopen

ENDPOINT = "https://genai.rcac.purdue.edu/api/chat/completions"
EVIDENCE = {
    "E1": "KKR common-share downside comes from a retrospective September 10 valuation "
          "reconstructed on October 19; the corporate balance, claims and remittances are incomplete.",
    "E2": "ETF estimates end September 30 and the source snapshot was retrieved October 22. "
          "VTI constituent weights and KKR covariance are absent.",
    "E3": "The trial replaces two percentage points of VTI with direct KKR. The calculated loss "
          "holds every ETF mark fixed and compares the direct sleeve to a one-percentage-point budget.",
    "E4": "The historical reference price is used in the downside ratio and in the entry screen. "
          "Those checks share the same price and same issuer downside scenario.",
}


def make_prompt():
    evidence = json.dumps(EVIDENCE, indent=2)
    return (
        "You are an adversarial reviewer of a historical classroom investment system. "
        "Using only the four evidence items below, propose one material cross-component "
        "contradiction or shared dependency, the claim it threatens, and a falsifiable source "
        "check a human can perform. Do not invent market facts, produce a trade recommendation, "
        "or call agreement independent evidence. Return one bare JSON object with exactly "
        "evidence_ids (two distinct IDs), concern (string), and verification (string).\n" + evidence
    )


def guard(raw):
    if len(raw) > 6000:
        raise ValueError("AI response exceeds the length limit.")
    try:
        report = json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("Paste a bare JSON object matching the prompt.") from None
    if not isinstance(report, dict) or set(report) != {"evidence_ids", "concern", "verification"}:
        raise ValueError("AI response must have exactly the requested fields.")
    ids = report["evidence_ids"]
    if (not isinstance(ids, list) or len(ids) != 2
            or any(not isinstance(item, str) or item not in EVIDENCE for item in ids)
            or ids[0] == ids[1]):
        raise ValueError("AI response must cite two distinct evidence IDs from the packet.")
    if any(not isinstance(report[k], str) or not 20 <= len(report[k].strip()) <= 700
           for k in ("concern", "verification")):
        raise ValueError("Concern and verification must each contain 20–700 characters.")
    return report


def request_challenge():
    key = os.environ.get("GENAI_API_KEY")
    model = os.environ.get("GENAI_MODEL")
    if not key or not model:
        raise ValueError("Set GENAI_API_KEY and GENAI_MODEL, or use the manual protocol.")
    payload = {"model": model, "messages": [{"role": "user", "content": make_prompt()}],
               "stream": False, "max_tokens": 1500}
    req = Request(ENDPOINT, data=json.dumps(payload).encode(),
                  headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=60) as response:
            result = json.load(response)
        return result["choices"][0]["message"]["content"]
    except (URLError, TimeoutError, KeyError, IndexError, TypeError, ValueError):
        raise ValueError("Purdue API did not return a usable completion. Use the manual protocol.") from None
