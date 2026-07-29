# src/model.py

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_absolute_percentage_error, mean_squared_error
from sklearn.model_selection import train_test_split

def get_csv() -> pd.DataFrame:
    try:
        df = pd.read_csv('data/data.csv')
        return df
    except FileNotFoundError:
        print("Error, couldn't find 'data.csv' in 'data/'.")

def execute_model(rating: int) -> None:
    df = get_csv()
    print(df.columns.tolist())
    X = df[['Rating']]
    y = df['Price']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model: LinearRegression = LinearRegression()

    model.fit(X_train, y_train)

    predicting_object: pd.DataFrame = pd.DataFrame({
        "Rating": [rating]
    })

    y_pred = model.predict(X_test)
    prediction = model.predict(predicting_object)
    mae: float = mean_absolute_error(y_pred, y_test)
    mape: float = mean_absolute_percentage_error(y_pred, y_test)
    mse: float = mean_squared_error(y_pred, y_test)

    print("--- Prediction ---")
    print(f"The model predicts: {prediction[0]:.2f}")
    print("--- Model performance ---")
    print(f"MAE [Mean Absolute Error]: {mae:.2f}")
    print(f"MAPE [Mean Absolute Percentage Error]: {mape:.2%}")
    print(f"MSE [Mean Squared Error]: {mse:.2f}")