from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np
import pandas as pd

def prepare_dataframe(df):

    df = df.copy()

    df["fecha"] = pd.to_datetime(df["fecha"])

    df["ventas"] = pd.to_numeric(df["ventas"])

    return df

def split_data(df):
    split_index = int(len(df)*0.8)
    train_df = df.iloc[:split_index].reset_index(drop=True)
    test_df = df.iloc[split_index:].reset_index(drop=True)
    return train_df,test_df

def get_seasonal_period(df,frequency):
    n = len(df)
    
    if frequency =="D":
        if n>14:
            return 7
        return None
    
    elif frequency == "W":
        if n >=104:
            return 52
        elif n >=8:
            return 4 
        return None
    
    else:
        if n>24:
            return 12
        return None


def fit_model(df,frequency):
    seasonal_period = get_seasonal_period(df,frequency)
    if seasonal_period:
        model = ExponentialSmoothing(
            df["ventas"],
            trend="add",
            seasonal="add",
            seasonal_periods=seasonal_period)
    else:
        model = ExponentialSmoothing(
            df["ventas"],
            trend="add",
            seasonal="add",
            seasonal_periods=None)    
    fitted_model = model.fit()
    return fitted_model

def generate_forecast(model, periods, last_date, frequency):
    prediction = model.forecast(int(periods))
    future_dates = pd.date_range(
        start=last_date,
        periods=int(periods) + 1,
        freq=frequency
    )[1:]
    forecast = pd.DataFrame({
        "ds": future_dates,
        "yhat": prediction.values
    })
    return forecast

def evaluate_model(model, test_df):

    periods = len(test_df)
    prediction = model.forecast(periods)
    real = test_df["ventas"].values
    pred = prediction.values
    mae = mean_absolute_error(real, pred)
    rmse = np.sqrt(mean_squared_error(real, pred))
    mask = real != 0
    mape = np.mean(
        np.abs(real[mask] - pred[mask]) / real[mask]
    ) * 100
    return {
        "mae": mae,
        "rmse": rmse,
        "mape": mape
    }

def execute_model(df, periods, frequency):
    history = df
    df = prepare_dataframe(df)
    train_df, test_df = split_data(df)
    evaluation_model = fit_model(train_df,frequency)
    evaluation = evaluate_model(evaluation_model,test_df)
    model = fit_model(df,frequency)
    forecast = generate_forecast(model,periods,df["fecha"].max(),frequency)

    return {
        "id": "holt-winters",
        "model": model,
        "forecast": forecast,
        "evaluation": evaluation,
        "history": history
    }
