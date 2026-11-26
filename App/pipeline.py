import App.prophet as prophet
import App.holt_winters as holt_winters
import App.sarima as sarima
import App.xgboost as xgboost
import App.file_ingest as fi

def start_pipeline(df,periods,frequency,columna_fecha,columna_ventas):
    df = fi.clean_data(df,columna_fecha,columna_ventas)
    results =[]
    
    try:
        prophet_result = prophet.execute_model(df,periods,frequency)
        results.append(prophet_result)
        yield {
            "type":"status",
            "message":"Entrenando modelo Prophet",
            "progress": 20}
        
    except Exception as e:
        print(e)
        
    
    try:
        holt_winters_result = holt_winters.execute_model(df,periods,frequency)
        results.append(holt_winters_result)
        yield{"type":"status","message":"Entrenando modelo Holt-Winters","progress":40}
    except Exception as e:
        print(e)
        
    try:   
        sarima_result = sarima.execute_model(df,periods,frequency)
        results.append(sarima_result)
        yield{"type":"status","message":"Entrenando modelo SARIMA","progress":60}
        
    except Exception as e:
        print(e)
    
    try:
        xgboost_result = xgboost.execute_model(df,periods,frequency)
        results.append(xgboost_result)
        yield{"type":"status","message":"Entrenando modelo XGBoost","progress":80}

    except Exception as e:
        print(e)
            
    
    
    best = results[0]
    for result in results:
        print(f"========={result['id']}=============")
        print(result["forecast"])
        print(result["evaluation"])
        if result["evaluation"]["mape"] <= best["evaluation"]["mape"]:
            best = result
    
    print(f"EL MEJOR MODELO {best['id']}")
    
    yield {"type":"result","message":"Entrenamiento completado","progress":100,"best_model":best,"history":df,"results":results}