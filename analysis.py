"""Reproduce the archived issuer-to-allocation decision and evidence packet."""
import argparse
from dataclasses import asdict, dataclass
from datetime import date
import json
import math
from pathlib import Path

import numpy as np

from issuer import am_model
from issuer.defense_analysis import total_value
from portfolio import search

ROOT = Path(__file__).resolve().parent
ISSUER_DATE = "2026-09-10"
PORTFOLIO_END = "2026-09-30"
MODEL_VERSION = "Project1-2026-10-19-fee-plus-carry"
BASE_WACC = am_model.SCENARIOS["downside"]["wacc"]
TRIAL_WEIGHT = .02
LOSS_LIMIT = .01
ENTRY_DISCOUNT = .20


def read_data(name):
    return json.loads((ROOT / "data" / name).read_text())


@dataclass(frozen=True)
class IssuerStress:
    ticker: str
    reference_date: str
    unit: str
    case: str
    version: str
    reference_price: float
    value: float


def issuer_stress(downside_wacc):
    if not .03 < downside_wacc <= .50:
        raise ValueError("Downside WACC must exceed 3% and be at most 50%.")
    assumptions = dict(am_model.A, **am_model.SCENARIOS["downside"])
    assumptions["wacc"] = downside_wacc
    downside = total_value(assumptions, carry_growth=0, carry_cash_conversion=.5)
    return IssuerStress("KKR", ISSUER_DATE, "USD/share", "downside", MODEL_VERSION,
                        am_model.A["market_reference"], downside["price"])


def admission(stress, equity_weight):
    contract = (stress.ticker, stress.reference_date, stress.unit, stress.case, stress.version)
    if contract != ("KKR", ISSUER_DATE, "USD/share", "downside", MODEL_VERSION):
        raise ValueError("Issuer-to-portfolio contract mismatch: ticker, date, units, scenario or version.")
    if not (math.isfinite(stress.reference_price) and stress.reference_price > 0
            and math.isfinite(stress.value) and 0 <= equity_weight <= 1):
        raise ValueError("Invalid issuer value, reference price or funding weight.")
    stress_price = max(0., stress.value)
    down = max(0., 1 - stress_price / stress.reference_price)
    loss = TRIAL_WEIGHT * down
    entry_ceiling = stress_price * (1 - ENTRY_DISCOUNT)
    checks = {
        "downside_margin": bool(stress.reference_price <= entry_ceiling),
        "direct_loss_budget": bool(loss <= LOSS_LIMIT),
        "vti_funding": bool(equity_weight >= TRIAL_WEIGHT),
    }
    return {
        "issuer_downside_fraction": down, "trial_portfolio_loss_fraction": loss,
        "historical_entry_ceiling": entry_ceiling,
        "trial_funding_weights": {"VTI_reduction": TRIAL_WEIGHT, "KKR_increase": TRIAL_WEIGHT},
        "checks": checks,
        "screen": "ELIGIBLE FOR RESEARCH REVIEW" if all(checks.values()) else "DO NOT ADD",
    }


def decision(downside_wacc=BASE_WACC):
    data = read_data("project2-estimates.json")
    estimates = data["estimates"]
    mandate = read_data("project2-mandate.json")
    if (estimates["labels"] != mandate["tickers"] or estimates["labels"] != ["VTI", "BND", "SGOV"]
            or estimates["price_end"] != PORTFOLIO_END
            or date.fromisoformat(estimates["price_end"]) < date.fromisoformat(ISSUER_DATE)):
        raise ValueError("Unexpected ETF universe or snapshot date.")
    floor = mandate["objective_annual_decimal"]
    reserve = mandate["reserve_minimum"]
    covariance = np.array(estimates["covariance"])
    returns = np.array(estimates["returns"])
    benchmark = np.array([.60, .40, 0.])
    candidate = search(returns, covariance, mandate["reserve_eligible"], floor, reserve)
    if candidate is None:
        raise ValueError("Archived mandate has no feasible ETF candidate.")
    stress = issuer_stress(downside_wacc)
    archived = read_data("project1-defense.json")["cases"]
    return {
        "status": "RETROSPECTIVE CLASSROOM SCREEN",
        "finance_action": "WATCH / DEFER — 0% direct KKR; no ETF reallocation",
        "system_action": "REVISE — research only",
        "issuer": asdict(stress),
        "issuer_cases_usd_per_share": {name: item["price"] for name, item in archived.items()},
        "downside_wacc": downside_wacc,
        "portfolio": {
            "end": PORTFOLIO_END, "months": estimates["observations"],
            "assets": estimates["labels"], "candidate": candidate,
            "benchmark": {"weights": benchmark.tolist(), "return": float(benchmark @ returns),
                          "volatility": float(np.sqrt(benchmark @ covariance @ benchmark)),
                          "passes_reserve": bool(benchmark[2] >= reserve)},
            "return_floor": floor, "reserve_floor": reserve,
        },
        "policy_assumptions": {"trial_weight": TRIAL_WEIGHT, "loss_limit": LOSS_LIMIT,
                               "entry_discount": ENTRY_DISCOUNT},
        "admission": admission(stress, candidate["weights"][0]),
        "scope": "Issuer-only mark-to-scenario shock. ETF marks fixed; indirect KKR overlap, "
                 "total portfolio drawdown, KKR covariance, expected return and costs excluded.",
        "timing": "September 10 issuer reference reconstructed October 19 plus September 30 ETF "
                  "estimates retrieved October 22. This combined screen could not have run "
                  "point-in-time on September 10.",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--downside-wacc", type=float, default=BASE_WACC,
                        help="Annual decimal rate. Leave blank to reproduce the baseline.")
    args = parser.parse_args()
    try:
        print(json.dumps(decision(args.downside_wacc), indent=2, allow_nan=False))
    except ValueError as error:
        parser.exit(2, f"Decision unavailable: {error}\n")
