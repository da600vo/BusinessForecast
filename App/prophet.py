

from prophet import Prophet
from sklearn.metrics import mean_absolute_error,mean_squared_error
import numpy as np
import pandas as pd

def prepare_dataframe(df):
    df = df.rename(columns={
    "fecha": "ds",
    "ventas": "y"})
    df["ds"] = pd.to_datetime(df["ds"])
    df["y"] = pd.to_numeric(df["y"])
    return df

def split_data(df):
    split_index = int(len(df)*0.8)
    train_df = df.iloc[:split_index]
    test_df = df.iloc[split_index:]
    train_df = train_df.reset_index(drop=True)
    test_df = test_df.reset_index(drop=True)
    return train_df,test_df
    


def fit_model(df):
    
    print(df)
    model = Prophet()

    model.fit(df)

    return model

def generate_forecast(model,periods,frequency="D"):
    future = model.make_future_dataframe(periods=int(periods),freq = frequency)
    forecast = model.predict(future)
    return forecast

def evaluate_model(model,test_df,frequency):
    periods = len(test_df)
    test_forecast = generate_forecast(model,periods,frequency)
    test_forecast = test_forecast.tail(periods)
    real = test_df["y"].values
    pred = test_forecast["yhat"].values
    mae = mean_absolute_error(real,pred)
    rmse = np.sqrt(mean_squared_error(real,pred))
    mask = real != 0
    mape = np.mean(np.abs(real[mask]-pred[mask])/real[mask])*100
    return {"mae":mae,"rmse":rmse,"mape":mape}
    
    
    


def execute_model(df,periods,frequency):
    history = df
    df = prepare_dataframe(df)
    train_df,test_df = split_data(df)
    evaluation_model = fit_model(train_df)
    evaluation = evaluate_model(evaluation_model,test_df,frequency)
    model = fit_model(df)
    forecast = generate_forecast(model,periods,frequency)
    forecast = forecast[forecast["ds"] > df["ds"].max()]
    df = df.rename(columns={
    "ds": "fecha",
    "y": "ventas"})
    return {"id":"prophet","model":model,"forecast":forecast,"evaluation":evaluation,"history":history}