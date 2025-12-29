from sklearn.linear_model import LinearRegression
import numpy as np

def predict_sales(df):
    df['Day'] = np.arange(len(df))

    X = df[['Day']]
    y = df['Sales']

    model = LinearRegression()
    model.fit(X, y)

    future_day = [[len(df) + 1]]
    prediction = model.predict(future_day)

    return round(prediction[0], 2)
