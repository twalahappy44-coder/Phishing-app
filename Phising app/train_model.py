import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

from feature_extract import extract_features

# Load dataset
data = pd.read_csv(
    "phishing_dataset.csv"
)

# Generate features
X = data["url"].apply(
    extract_features
)

X = pd.DataFrame(
    X.tolist()
)

# Labels
y = data["label"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42,

    stratify=y

)

# Train RF
model = RandomForestClassifier(

    n_estimators=100,

    random_state=42

)

model.fit(

    X_train,

    y_train

)

# Save model
joblib.dump(

    model,

    "phishing_model.pkl"

)

print(

"Model created successfully"

)