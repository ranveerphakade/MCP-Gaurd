import numpy as np
from sentence_transformers import SentenceTransformer

# Load the sentence transformer model globally for efficiency
# This model converts natural language prompts into numerical vectors (embeddings)
try:
    embedder = SentenceTransformer('all-MiniLM-L6-v2')
except Exception as e:
    print(f"Warning: Could not load SentenceTransformer: {e}")
    embedder = None

def get_text_embeddings(prompts: list) -> np.ndarray:
    """
    Converts a list of text strings into a 2D numpy array of embeddings.
    """
    if embedder is None:
        raise RuntimeError("SentenceTransformer model is not loaded.")
    
    # Generate embeddings (batch processing)
    embeddings = embedder.encode(prompts, show_progress_bar=False)
    return embeddings

def extract_structured_features(df) -> np.ndarray:
    """
    Extracts the structured feature columns from the dataframe.
    """
    feature_columns = [
        "override_phrase_detected",
        "sensitive_tool",
        "tool_risk_level",
        "prompt_length"
    ]
    
    return df[feature_columns].values

def build_feature_matrix(df) -> np.ndarray:
    """
    Combines the text embeddings with the structured tabular features
    into a single hybrid feature matrix.
    """
    prompts = df["prompt"].tolist()
    
    # 1. Text Features (Embeddings)
    embeddings = get_text_embeddings(prompts)
    
    # 2. Structured Features
    structured_features = extract_structured_features(df)
    
    # 3. Combine them horizontally
    combined_features = np.hstack((embeddings, structured_features))
    
    return combined_features
