# VantageFlow

**AI-Assisted Business Analytics Platform for Instant, Privacy-First CSV Exploration**

## Overview

**VantageFlow** is a lightweight, zero-configuration business analytics application built with Streamlit, Pandas, Plotly, and Google Gemini. It transforms raw CSV datasets into interactive KPIs, trend visualizations, executive summaries, and conversational data insights entirely in memory—without requiring SQL queries, database schemas, or persistent cloud storage.

---

## The Work

VantageFlow implements a decoupled, modular analytics pipeline designed for rapid exploratory analysis:

1. **Automated CSV Ingestion & Schema Inference (`data_processor.py`)**
   - Validates uploaded CSV files in memory and automatically detects date, numeric, and categorical columns.
   - Parses dates flexibly, coerces numeric metrics, sorts records chronologically, and extracts dataset metadata without manual schema setup.

2. **Deterministic Analytics Engine (`analytics_engine.py`)**
   - Computes all mathematical metrics deterministically using Pandas and NumPy: totals, averages, medians, standard deviations, min/max bounds, period-over-period growth rates, monthly and weekly aggregations, category breakdowns, best/worst performing periods, and correlation matrices.
   - Generates structured, pre-calculated summary context so numerical values are always exact.

3. **Interactive Visualization Layer (`chart_builder.py`)**
   - Renders nine interactive Plotly chart types—Bar, Line, Area, Pie, Donut, Scatter Plot, Stacked Bar, Histogram, and Correlation Heatmap—filtered dynamically by date range (`All`, `Week`, `Month`, `6 Mo`, or `Custom`), metric, and category.

4. **Context-Bounded AI Assistant (`gemini_handler.py`)**
   - Integrates Google Gemini (`gemini-2.5-flash`) using a user-supplied, session-only API key to generate executive summaries and answer natural-language questions.
   - Enforces strict prompt boundaries so the AI responds only using pre-computed analytics context and refuses off-topic queries.

5. **Unified Workstation & Documentation UI (`app.py`, `info_page.py`, `styles.py`)**
   - Presents all KPIs, charts, AI summaries, dataset inspection tables, and conversational Q&A inside a single light-themed interface styled in violet, lavender, purple, white, pink, and magenta, alongside an in-app onboarding and privacy documentation view.

---

## The Need

Decision-makers, analysts, and product teams frequently encounter bottlenecks when working with day-to-day tabular exports:

- **Spreadsheet Overhead:** Manually building pivot tables, formatting charts, and recalculating period-over-period growth in spreadsheets for every new CSV is slow and error-prone.
- **High Setup Barrier in BI Tools:** Traditional Business Intelligence platforms require database connections, ETL pipelines, user provisioning, and schema configuration before a single chart can be viewed.
- **Data Privacy Risks:** Uploading sensitive sales, operations, or customer CSVs into third-party persistent workspaces introduces storage and retention exposure.
- **LLM Hallucination Risk:** Feeding raw CSV rows directly to a general-purpose language model frequently leads to arithmetic errors and fabricated metrics.

---

## The Significance

VantageFlow addresses these gaps by combining zero-setup usability with strict architectural safeguards:

- **Stateless, Privacy-First Execution:** All uploaded data, computed aggregations, API credentials, and AI conversations reside strictly in ephemeral session memory and disappear when the session ends or the browser refreshes.
- **Deterministic Math + Bounded AI:** Separating Pandas calculation (`analytics_engine.py`) from natural-language interpretation (`gemini_handler.py`) eliminates AI arithmetic hallucinations while preserving conversational clarity.
- **Zero-Configuration Accessibility:** Anyone with a structured CSV containing a date column and numeric metrics can go from raw file to multi-chart exploration and executive insights in seconds—no SQL, database, or account required.

---

## Project Structure

```text
VantageFlow/
├── app.py                 # Main Streamlit application and session controller
├── data_processor.py      # CSV validation, schema inference, and metadata extraction
├── analytics_engine.py    # Deterministic KPI, growth, trend, and correlation engine
├── chart_builder.py       # Styled Plotly visualization wrappers
├── gemini_handler.py      # Context-bounded Gemini AI summary and Q&A handler
├── info_page.py           # In-app onboarding, CSV guide, and privacy documentation
├── styles.py              # Single light-theme CSS design system
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

## CSV Requirements

To analyze a dataset in VantageFlow, the CSV must include:
- **At least one Date column** (e.g., `Date`, `Timestamp`, `Created_At`)
- **At least one Numeric column** (e.g., `Revenue`, `Sales`, `Quantity`)
- **Optional Categorical columns** (e.g., `Region`, `Product`, `Category`) for breakdown views

## Running Locally

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

*(Optional)* Add a Gemini API key in the sidebar during your session to enable AI executive summaries and dataset Q&A.
