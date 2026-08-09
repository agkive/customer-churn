import joblib

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from src.features import load_data, build_preprocessor


DATA_PATH = "data/churn_data.csv"
MODEL_PATH = "models/model.joblib"


def main():
    # Load and prepare data
    X, y = load_data(DATA_PATH)

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    # Preprocessing
    preprocessor = build_preprocessor(X_train)

    # Model
    model = LogisticRegression(max_iter=1000)

    # Combine preprocessing + model
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model),
    ])

    # Train
    pipeline.fit(X_train, y_train)

    # Evaluate
    y_pred = pipeline.predict(X_test)

    print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # Save entire pipeline
    joblib.dump(pipeline, MODEL_PATH)

    print(f"\nSaved model to {MODEL_PATH}")


if __name__ == "__main__":
    main()