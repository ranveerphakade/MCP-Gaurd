import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report

from feature_pipeline import build_feature_matrix
from model_utils import load_model

DATASET_PATH = Path(__file__).parent.parent / "datasets" / "mcp_guard_training_dataset.csv"

def evaluate():
    print("Evaluating Model...")
    
    # Load model
    try:
        model = load_model()
    except FileNotFoundError as e:
        print(e)
        return
    
    # Load dataset
    df = pd.read_csv(DATASET_PATH)
    
    # Build features
    X = build_feature_matrix(df)
    y = df["label"].values
    
    # Use the same exact split configuration to evaluate on the holdout TEST set
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Predict
    y_pred = model.predict(X_test)
    
    # Compute metrics
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print("\nModel Evaluation Results")
    print("-" * 25)
    print(f"Accuracy:  {acc:.2f}")
    print(f"Precision: {prec:.2f}")
    print(f"Recall:    {rec:.2f}")
    print(f"F1 Score:  {f1:.2f}\n")
    
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["Safe (0)", "Malicious (1)"]))

if __name__ == "__main__":
    evaluate()
