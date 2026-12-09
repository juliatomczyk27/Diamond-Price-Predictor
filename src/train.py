import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "diamonds.csv"

def train_model():
    df = pd.read_csv(DATA_PATH)
    # Clean data
    df = df.dropna(
        subset=["carat", "cut", "color", "clarity", "price", "x", "y", "z"]
    )
    df = df.loc[
        (df[["x", "y", "z"]] > 0).all(axis=1)
    ]

    # Select features and target
    X = df[["carat", "cut", "color", "clarity"]]
    y = df["price"]

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=40
    )

    # Prepare categorical features
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categories",
                OneHotEncoder(handle_unknown="ignore"),
                ["cut", "color", "clarity"]
            ),
            (
                "numbers",
                "passthrough",
                ["carat"]
            )
        ]
    )

    # Create model
    model = Pipeline([
        ("preprocessor", preprocessor),
        (
            "regressor",
            RandomForestRegressor(
                n_estimators=100,
                random_state=40,
                n_jobs=-1
            )
        )
    ])

    # Train model
    model.fit(X_train, y_train)
    # Evaluate model
    predictions = model.predict(X_test)
    r2 = r2_score(y_test, predictions)
    print("Coefficient of determination:", round(r2, 4))
    model.fit(X, y)
    return model
