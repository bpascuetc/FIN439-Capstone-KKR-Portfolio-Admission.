I used OpenAI Codex to help design the integration, write and test code, and draft the documentation. The app can use Purdue GenAI Studio to propose an evidence challenge.

The analysis and decision are mine when I approve this draft and verify the evidence. This project is for education, not investment advice.

# KKR Portfolio Admission

A historical decision-support app for a student investment committee. It passes a Project 1 KKR downside valuation to a portfolio admission screen that uses the Project 2 ETF candidate as the reference funding portfolio.

## Run it

From the repository root with Python 3.12 or 3.13:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
python verify.py
python -m streamlit run app.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. Open the Local URL printed by Streamlit. At baseline the app should show **WATCH / DEFER**, **REVISE**, **$27.23/share** KKR downside, and **1.46%** direct-sleeve loss. The named saved output is [visible/baseline.json](visible/baseline.json). The app can download its current result. At baseline the download matches the saved JSON by content.

The KKR trial would replace 2 percentage points of VTI. The app does not post a trade. The source windows, assumptions, rules and required reversal evidence are in the [decision memo](docs/decision-memo.md).

## Code and evidence

- `issuer/am_model.py` and `issuer/defense_analysis.py` retain the Project 1 model and carry economics. The import was adapted for packaging. The capstone recalculates the downside case and keeps the archived other cases as context.
- `portfolio.py` retains the Project 2 grid optimizer. It reruns from the frozen derived means and covariance in `data/project2-estimates.json`. Original provider price rows stay out of this bundle.
- `analysis.py` checks the cross-component contract, computes the position-size stress and produces the JSON. `app.py` serves the same calculation.
- `ai_review.py` → `request_challenge()` sends the exact evidence prompt to Purdue GenAI Studio. `guard()` requires grounded structured output. A human source check and disposition are required to assemble a review packet. Missing or malformed model output holds that packet.

## AI challenge

For the live route, set `GENAI_API_KEY` and `GENAI_MODEL` as environment variables in your own terminal before starting Streamlit. Use a model ID available in your account and follow the [Purdue RCAC instructions](https://docs.rcac.purdue.edu/services/genai/api/). The baseline numbers require no API key. The app sends only the displayed evidence packet. If access fails, copy the exact prompt shown in the app, paste the raw completion back and record the tool/model/date, your independent check and disposition. Do not put credentials in a file you publish.

The WACC control is for historical scenarios. For the **official locked test**, leave it at baseline until the student-authored, AI-off prediction is committed and pushed. Follow [the validation record](docs/validation-and-ai-use.md).

Read [the submission manifest](docs/manifest.md) for delivery status and [the launch post](docs/launch-post.md) for the public-facing draft.

I am a student, not a financial professional. This document was prepared for FIN 43900 (AI Finance Applications, Purdue) as a class learning exercise. It is not professional investment research or financial advice. I used OpenAI Codex to help with research, analysis, calculations, and drafting. Any remaining errors are my own.
