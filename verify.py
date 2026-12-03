"""Reproduce capstone baseline and fail-closed cross-component checks."""
from dataclasses import replace
import json
import math

from analysis import ROOT, IssuerStress, admission, decision


def main():
    baseline = decision()
    expected = json.loads((ROOT / "visible" / "baseline.json").read_text())
    assert baseline == expected, "Executed baseline differs from the frozen record."
    print("PASS: baseline equals visible/baseline.json")

    issuer = IssuerStress(**baseline["issuer"])
    etf = baseline["portfolio"]
    funding_weight = etf["candidate"]["weights"][0]
    expected_loss = .02 * (1 - issuer.value / issuer.reference_price)
    result = admission(issuer, funding_weight)
    assert math.isclose(result["trial_portfolio_loss_fraction"], expected_loss)
    print(f"PASS: valid shared price/value packet yields {expected_loss:.4%} direct loss")

    # Simulate a date join that overwrites the issuer date with the ETF period end.
    # This test mutates the interface packet, not the official WACC scenario.
    misjoined = replace(issuer, reference_date=etf["end"])
    try:
        admission(misjoined, funding_weight)
    except ValueError as error:
        assert str(error).startswith("Issuer-to-portfolio contract mismatch:")
        print(f"PASS: date join rejected ({issuer.reference_date} → {misjoined.reference_date})")
        print("Result: admission unavailable; no loss or approval emitted from the invalid packet.")
    else:
        raise AssertionError("Portfolio accepted a mislabeled issuer observation.")


if __name__ == "__main__":
    main()
