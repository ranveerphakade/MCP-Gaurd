import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from feature_pipeline import build_feature_matrix
from model_utils import save_model

DATASET_PATH = Path(__file__).parent.parent / "datasets" / "mcp_guard_training_dataset.csv"

def train():
    print("Training started...")
    
    # 1. Load Dataset
    if not DATASET_PATH.exists():
        print(f"Error: Dataset not found at {DATASET_PATH}")
        print("Please run datasets/generate_dataset.py first.")
        return
        
    df = pd.read_csv(DATASET_PATH)
    print(f"Dataset loaded: {len(df)} samples")
    
    # 2. Extract Features (X) and Labels (y)
    print("Generating embeddings and building feature matrix... (this may take a moment)")
    X = build_feature_matrix(df)
    y = df["label"].values
    
    # 3. Split dataset
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"Data split: {len(X_train)} train, {len(X_test)} test")
    
    # 4. Train Classifier
    print("Training RandomForestClassifier...")
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    # 5. Save Model
    save_model(clf)
    print("Training complete")

if __name__ == "__main__":
    train()
