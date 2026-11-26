from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
import pandas as pd
import numpy as np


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

def calculate_lags(df):
    n = len(df)
    if n<=60:
        nlags = 7
    elif n<=160:
        nlags=14
    elif n<=365:
        nlags=30
    else:
        nlags =60
    return nlags

def create_features(df,n_lags):
    df = df.copy()
    for i in range(1, n_lags + 1):
        df[f"lag_{i}"] = df["ventas"].shift(i)
    df = df.dropna().reset_index(drop=True)
    return df

def fit_model(df):
    X = df.drop(columns=["fecha","ventas"])
    y = df["ventas"]
    model = XGBRegressor(
        objective="reg:squarederror",
        n_estimators=200,
        learning_rate=0.05,
        max_depth=5,
        random_state=42)
    model.fit(X, y)
    return model

def generate_forecast(model, df, periods, frequency,n_lags):

    history = df[["fecha","ventas"]].copy()
    predictions = []
    for _ in range(periods):
        features = create_features(history,n_lags)
        last_row = features.iloc[[-1]]
        next_prediction = model.predict(last_row.drop(columns=["fecha","ventas"]))[0]
        next_date = history["fecha"].max() + pd.tseries.frequencies.to_offset(frequency)
        history.loc[len(history)] = {
            "fecha": next_date,
            "ventas": next_prediction
        }
        predictions.append({
            "ds": next_date,
            "yhat": next_prediction
        })
    forecast = pd.DataFrame(predictions)
    return forecast
def evaluate_model(model, train_df, test_df, n_lags):
    history = pd.concat([train_df[["fecha","ventas"]],test_df[["fecha","ventas"]]]).reset_index(drop=True)
    features = create_features(
        history,
        n_lags
    )
    test_features = features.iloc[len(train_df)-n_lags:]
    x_test = test_features.drop(
        columns=["fecha","ventas"]
    )
    y_test = test_features["ventas"]
    prediction = model.predict(x_test)
    mae = mean_absolute_error(
        y_test,
        prediction
    )
    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            prediction
        )
    )
    mask = y_test != 0
    mape = np.mean(
        np.abs(
            y_test[mask]-prediction[mask]
        )
        /
        y_test[mask]
    ) * 100
    return {
        "mae":mae,
        "rmse":rmse,
        "mape":mape
    }

def execute_model(df,periods,frequency):
    periods = int(periods)
    history = df
    df = prepare_dataframe(df)
    n_lags = calculate_lags(df)
    df =create_features(df,n_lags)
    train_df,test_df =split_data(df)
    train_model = fit_model(train_df)
    evaluation = evaluate_model(train_model,train_df,test_df,n_lags)
    model = fit_model(df)
    forecast = generate_forecast(model,df,periods,frequency,n_lags)
    return {
        "id": "xgboost",
        "model": model,
        "forecast": forecast,
        "evaluation": evaluation,
        "history": history
    }