# Business Forecast AI

A desktop app for forecasting business sales. Load your sales history, and the app trains several forecasting models, picks the most accurate one, and shows the results on a dashboard. An optional AI analyst explains them.

Built with Python and CustomTkinter. The interface is in Spanish.

## Features

- **Easy data loading**: import `.csv`, `.xls` or `.xlsx` files. The app detects the date and sales columns automatically (it recognises names like `fecha`, `date`, `ventas`, `sales`, `revenue`, `importe`, `total`), and you can preview the data and change the columns it picked.
- **Automatic data cleaning**: drops invalid dates and values, negative sales and duplicates, and adds up sales that share a date. You need at least 30 data points.
- **Four forecasting models trained together**:
  - Prophet
  - Holt-Winters (exponential smoothing)
  - SARIMA
  - XGBoost (using lag features)
- **Picks the best model for you**: each model is tested on held-out data with MAE, RMSE and MAPE, and the one with the lowest MAPE wins.
- **Settings you control**: the forecast horizon (how many periods ahead) and the frequency (daily, weekly or monthly).
- **Interactive dashboard**: a forecast table, plus a chart of your history next to the prediction.
- **Export**: save results as Excel, CSV or a PDF report with the chart included.
- **AI business analyst (optional)**: chat about your forecast (trends, risks, seasonality, recommendations) through the OpenAI API, with answers that stream in as they're written.

## Installation

Requires **Python 3.10+** on Windows.

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

python -m venv venv
venv\Scripts\activate

pip install customtkinter CTkToolTip pandas numpy openpyxl matplotlib prophet statsmodels scikit-learn xgboost reportlab openai
```

## Usage

```bash
python main.py
```

1. Load your sales file, and check or choose the date and sales columns.
2. Set the forecast horizon and the frequency, then start training.
3. Look over the best model on the dashboard, export the results, or open the AI analyst.

## OpenAI API key (for the AI analyst)

The forecasting works without a key. You only need one for the AI analyst chat.

1. Get a key at <https://platform.openai.com/api-keys>.
2. In the app's dashboard, paste it into the **"OpenAI API Key"** field and click **"Guardar API Key"**.

The key is saved **on your computer only**, at:

```
%APPDATA%\BusinessForecastAI\config.json
```

It is never stored in the project folder, so it never ends up on GitHub. Each user enters their own key.

> **Security note:** Never commit API keys. The `.env` file is already listed in `.gitignore`. If a key is ever pushed by mistake, revoke it on the OpenAI dashboard right away and create a new one.

## Building the executable (optional)

The app can be packaged as a standalone `.exe` with PyInstaller:

```bash
pip install pyinstaller
pyinstaller main.spec
```

The executable appears in `dist/BusinessForecastAI.exe`.

## Project structure

```
main.py              # Entry point
App/                 # Data handling, forecasting models, pipeline, exports, AI client
Graphic/             # Windows: data loading, training, dashboard
Data/                # Keywords used to detect columns
DataStructures/      # Helper data structures
assets/              # Icons and splash image
```

## License

This project is licensed under the **GNU General Public License v3.0**. See [LICENSE](LICENSE) for details.

© 2026 C Software Solutions
