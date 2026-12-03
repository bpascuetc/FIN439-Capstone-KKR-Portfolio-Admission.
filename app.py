"""Streamlit committee desk for the integrated capstone."""
import json

import streamlit as st

from ai_review import EVIDENCE, guard, make_prompt, request_challenge
from analysis import BASE_WACC, decision

st.set_page_config(page_title="KKR Portfolio Admission", layout="wide")
st.title("KKR Portfolio Admission")
st.caption("FIN 43900 · Historical classroom case · Education, not investment advice")

with st.form("scenario"):
    st.subheader("Issuer scenario")
    wacc = st.number_input("Downside WACC (%)", 3.1, 50., BASE_WACC * 100, step=.1)
    st.form_submit_button("Recalculate issuer and portfolio screen")

try:
    report = decision(wacc / 100)
except ValueError as error:
    st.error(str(error))
    st.stop()

issuer, portfolio, screen = (report[key] for key in ("issuer", "portfolio", "admission"))
candidate = portfolio["candidate"]
st.subheader(report["finance_action"])
st.write(report["system_action"])
st.caption(report["timing"])
left, middle, right = st.columns(3)
left.metric("Archived KKR reference", f'${issuer["reference_price"]:.2f}/share')
middle.metric("Recalculated downside value", f'${issuer["value"]:.2f}/share')
right.metric("Direct-sleeve loss", f'{screen["trial_portfolio_loss_fraction"]:.2%}')
st.write(f'**Admission screen:** {screen["screen"]}. Historical entry ceiling '
         f'${screen["historical_entry_ceiling"]:.2f}/share.')
st.write(" · ".join(f"{name.replace('_', ' ')}: {'pass' if passed else 'fail'}"
                   for name, passed in screen["checks"].items()))
st.caption(report["scope"])

issuer_col, portfolio_col = st.columns(2)
with issuer_col:
    st.subheader("Archived issuer cases")
    st.table([{"Case": name.replace("_", " "), "USD/share": f"{value:.2f}"}
              for name, value in report["issuer_cases_usd_per_share"].items()])
with portfolio_col:
    st.subheader("Archived ETF diagnostics")
    rows = []
    for name, case in [("Constrained grid candidate", candidate), ("60/40 benchmark", portfolio["benchmark"])]:
        rows.append({"Case": name, "VTI/BND/SGOV": "/".join(f"{w:.0%}" for w in case["weights"]),
                     "Annual return": f'{case["return"]:.2%}', "Annual vol.": f'{case["volatility"]:.2%}'})
    st.table(rows)
    st.caption("Historical annual estimates. Return floor 6.5%, SGOV minimum 3%. "
               "The benchmark has no SGOV and fails the reserve rule.")

st.download_button("Download executed decision JSON", json.dumps(report, indent=2),
                   file_name="capstone-decision.json", mime="application/json")

st.subheader("Independent challenge required for the review packet")
st.write("The AI proposes a case-specific objection and a falsifiable check. A reviewer must "
         "resolve the objection before the packet can advance to committee research review.")
with st.expander("Exact prompt and manual protocol"):
    st.code(make_prompt(), language=None)
    st.write("If the Purdue API is unavailable, submit this exact prompt in a generative AI chat, "
             "paste the raw output below, and keep the tool, model, date and your source check.")
if st.button("Request Purdue GenAI Studio challenge"):
    try:
        st.session_state["raw_challenge"] = request_challenge()
    except ValueError as error:
        st.warning(str(error))
raw = st.text_area("Raw AI output", key="raw_challenge")
if raw.strip():
    try:
        response = guard(raw)
    except ValueError as error:
        st.error(str(error))
    else:
        st.text(response["concern"])
        st.text(response["verification"])
        for key in response["evidence_ids"]:
            st.text(f"{key}: {EVIDENCE[key]}")
        st.info("Structure passed. Independently check the cited evidence and the economic claim.")
        disposition = st.radio("Reviewer disposition", ["Pending", "Accept", "Modify", "Reject"])
        proof = st.text_area("Independent source, calculation and reason for disposition")
        if disposition != "Pending" and proof.strip():
            packet = {"scenario_wacc": wacc / 100, "prompt": make_prompt(), "raw_output": raw,
                      "disposition": disposition, "reviewer_evidence": proof}
            st.success("Review packet can advance to research review under the recorded disposition.")
            st.download_button("Download challenge record", json.dumps(packet, indent=2),
                               file_name="ai-challenge-record.json", mime="application/json")
        else:
            st.warning("Review packet held pending independent evidence and disposition.")
else:
    st.warning("Review packet held pending a guarded AI challenge.")
