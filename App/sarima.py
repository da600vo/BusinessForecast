from statsmodels.tsa.statespace.sarimax import SARIMAX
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
    train_df = df.iloc[:split_index].reset_index(drop = True)
    test_df = df.iloc[split_index:].reset_index(drop = True)
    return train_df,test_df

def fit_model(df,frequency):
    seasonal_periods = {
        "D":7,
        "W":4,
        "MS":12
    }

    m = seasonal_periods[frequency]

    model = SARIMAX(
        df["ventas"],
        order=(1,1,1),
        seasonal_order=(1,1,1,m)
    )

    fitted = model.fit(disp=False)

    return fitted

def generate_forecast(model,periods,frequency,df):
    forecast = model.forecast(steps=periods)
    
    future_dates = pd.date_range(start=df["fecha"].max()+pd.tseries.frequencies.to_offset(frequency),periods=periods,freq=frequency)

    forecast = pd.DataFrame({
        "ds":future_dates,
        "yhat":forecast.values
    })
    
    return forecast

def evaluate_model(model, test_df):

    periods = len(test_df)
    prediction = model.forecast(steps=periods)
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
    periods = int(periods)
    df = prepare_dataframe(df)
    train_df, test_df = split_data(df)
    evaluation_model = fit_model(train_df,frequency)
    evaluation = evaluate_model(evaluation_model,test_df)
    model = fit_model(df,frequency)
    forecast = generate_forecast(model,periods,frequency,df)

    return {
        "id": "sarima",
        "model": model,
        "forecast": forecast,
        "evaluation": evaluation,
        "history": history
    }
