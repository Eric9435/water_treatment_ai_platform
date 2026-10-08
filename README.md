# Water Treatment AI Platform

A local Streamlit prototype combining water-treatment calculations, diagnostics, sample-data machine learning, reporting, and simulation.

## Features

- Water-quality, membrane, pump, and energy analysis.
- Dashboard, executive summary, history, and comparison views.
- CSV upload and sample datasets.
- Random Forest risk-classifier training and inference modules.
- Forecasting and digital-twin scenario modules.
- CSV replay plus Modbus/OPC UA client scaffolding.
- SQLite records and CSV/PDF report generation.

## Technology

Python, Streamlit, Pandas, NumPy, Plotly, scikit-learn, Joblib, SQLite, ReportLab, AsyncUA, and PyModbus.

## Local development

Use Python 3 and an isolated virtual environment. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r water_treatment_ai_platform/requirements.txt
cd water_treatment_ai_platform
python -m streamlit run app.py
```

On Windows, activate the environment with `.venv\Scripts\activate` instead. Open the local URL printed by Streamlit, usually http://localhost:8501.

## Sample workflows

From the inner `water_treatment_ai_platform/` directory, train the sample classifier:

```bash
python -m ai.train
```

For CSV replay, use a separate terminal:

```bash
python run_realtime.py
```

Replay continuously rewrites `data/uploads/realtime_live.csv` from the sample data. Stop it with Ctrl+C. It demonstrates a data feed, not a physical plant connection.

## Repository map

| Directory | Purpose |
| --- | --- |
| `core/` | Process calculations, prediction, simulation, and services |
| `ai/` | Feature definitions, training entry point, and model artifacts |
| `ui/` | Streamlit pages and charts |
| `data/sample/` | Example inputs and training data |
| `storage/` and `database/` | Local persistence |
| `reports/` | Report generation |

## Validation boundaries

Sample classifier accuracy is not evidence of performance on real plant data. Review feature definitions, dataset size, train/test separation, and operational thresholds before use. Digital-twin calculations are simplified models; Modbus/OPC UA modules require device configuration and commissioning. This repository does not establish safety certification or automatic plant control.

## License

The application includes an [MIT license](water_treatment_ai_platform/LICENSE).

## Maintainer

[Aung Phone Myat (Eric)](https://github.com/Eric9435)
