import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error
)

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    LSTM,
    Dense,
    Dropout
)

from tensorflow.keras.callbacks import (
    EarlyStopping,
    ModelCheckpoint
)

# ==========================================
# Project Folders
# ==========================================

DATASET = "prediction/time_series_dataset.csv"

MODEL_FOLDER = "ml/models"

GRAPH_FOLDER = "ml/graphs"

OUTPUT_FOLDER = "ml/outputs"

os.makedirs(
    MODEL_FOLDER,
    exist_ok=True
)

os.makedirs(
    GRAPH_FOLDER,
    exist_ok=True
)

os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)

print("=" * 60)
print("MGRK UNIVERSITY")
print("LSTM LOAD PREDICTION")
print("=" * 60)

# ==========================================
# Load Dataset
# ==========================================

print("\nLoading Dataset...")

df = pd.read_csv(DATASET)

print(df.head())

print("\nDataset Shape")

print(df.shape)

# ==========================================
# Remove Missing Values
# ==========================================
# ==========================================
# Remove Missing Values
# ==========================================

df = df.ffill()

df = df.bfill()



# ==========================================
# Features
# ==========================================

features = [

    "CurrentUsers",

    "CPU",

    "Memory",

    "RequestsPerSecond",

    "ResponseTime"

]

target = "CPU"

dataset = df[
    features
]

print("\nSelected Features")

print(dataset.head())

# ==========================================
# Feature Scaling
# ==========================================

print("\nScaling Dataset...")

scaler = MinMaxScaler()

scaled_dataset = scaler.fit_transform(
    dataset
)

joblib.dump(

    scaler,

    os.path.join(

        MODEL_FOLDER,

        "scaler.save"

    )

)

print("Scaler Saved")

# ==========================================
# Sequence Length
# ==========================================

SEQUENCE = 10

X = []

y = []

print("\nCreating LSTM Sequences...")
# ==========================================
# Create Sequences
# ==========================================

for i in range(SEQUENCE, len(scaled_dataset)):

    X.append(
        scaled_dataset[
            i-SEQUENCE:i
        ]
    )

    # CPU column (index 1)
    y.append(
        scaled_dataset[i][1]
    )

X = np.array(X)

y = np.array(y)

print("Total Sequences :", len(X))

print("Input Shape :", X.shape)

print("Output Shape :", y.shape)

# ==========================================
# Train/Test Split
# ==========================================

split = int(len(X) * 0.80)

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]

print("\nTraining Samples :", len(X_train))

print("Testing Samples :", len(X_test))

# ==========================================
# Build LSTM Model
# ==========================================

print("\nBuilding LSTM Model...")

model = Sequential()

model.add(

    LSTM(

        64,

        return_sequences=True,

        input_shape=(

            X_train.shape[1],

            X_train.shape[2]

        )

    )

)

model.add(

    Dropout(0.2)

)

model.add(

    LSTM(

        32

    )

)

model.add(

    Dropout(0.2)

)

model.add(

    Dense(

        16,

        activation="relu"

    )

)

model.add(

    Dense(

        1

    )

)

model.compile(

    optimizer="adam",

    loss="mse",

    metrics=["mae"]

)

print("\nModel Summary\n")

model.summary()

# ==========================================
# Callbacks
# ==========================================

checkpoint = ModelCheckpoint(

    os.path.join(

        MODEL_FOLDER,

        "lstm_model.keras"

    ),

    save_best_only=True,

    monitor="val_loss"

)

early_stop = EarlyStopping(

    monitor="val_loss",

    patience=5,

    restore_best_weights=True

)

print("\nModel Created Successfully.")
# ==========================================
# Train Model
# ==========================================

print("\nStarting Training...\n")

history = model.fit(

    X_train,

    y_train,

    validation_data=(

        X_test,

        y_test

    ),

    epochs=30,

    batch_size=16,

    callbacks=[

        checkpoint,

        early_stop

    ],

    verbose=1

)

print("\nTraining Completed Successfully")

# ==========================================
# Save Final Model
# ==========================================

model.save(

    os.path.join(

        MODEL_FOLDER,

        "lstm_model.keras"

    )

)

print("Model Saved Successfully")

# ==========================================
# Save Training Loss Graph
# ==========================================

plt.figure(

    figsize=(10,5)

)

plt.plot(

    history.history["loss"],

    label="Training Loss"

)

plt.plot(

    history.history["val_loss"],

    label="Validation Loss"

)

plt.title(

    "LSTM Training Loss"

)

plt.xlabel(

    "Epoch"

)

plt.ylabel(

    "Loss"

)

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(

    os.path.join(

        GRAPH_FOLDER,

        "training_loss.png"

    )

)

plt.close()

print("Training Loss Graph Saved")

# ==========================================
# Predict CPU
# ==========================================

predictions = model.predict(

    X_test

)

dummy_prediction = np.zeros(

    (

        len(predictions),

        len(features)

    )

)

dummy_actual = np.zeros(

    (

        len(predictions),

        len(features)

    )

)

dummy_prediction[:,1] = predictions.flatten()

dummy_actual[:,1] = y_test

predicted_cpu = scaler.inverse_transform(

    dummy_prediction

)[:,1]

actual_cpu = scaler.inverse_transform(

    dummy_actual

)[:,1]

print("\nPrediction Completed")
# ==========================================
# Evaluation
# ==========================================

mae = mean_absolute_error(

    actual_cpu,

    predicted_cpu

)

rmse = np.sqrt(

    mean_squared_error(

        actual_cpu,

        predicted_cpu

    )

)

print("\n==============================")
print("MODEL EVALUATION")
print("==============================")

print(f"MAE  : {mae:.2f}")

print(f"RMSE : {rmse:.2f}")

# ==========================================
# Prediction Graph
# ==========================================

plt.figure(

    figsize=(12,5)

)

plt.plot(

    actual_cpu,

    label="Actual CPU",

    linewidth=2

)

plt.plot(

    predicted_cpu,

    label="Predicted CPU",

    linewidth=2

)

plt.title(

    "Actual vs Predicted CPU Usage"

)

plt.xlabel(

    "Samples"

)

plt.ylabel(

    "CPU Usage (%)"

)

plt.grid(True)

plt.legend()

plt.tight_layout()

plt.savefig(

    os.path.join(

        GRAPH_FOLDER,

        "prediction_graph.png"

    )

)

plt.close()

print("Prediction Graph Saved")

# ==========================================
# Pod Recommendation
# ==========================================

def recommend_pods(cpu):

    if cpu <= 30:

        return 1

    elif cpu <= 50:

        return 2

    elif cpu <= 70:

        return 3

    elif cpu <= 90:

        return 4

    else:

        return 5

recommended_pods = [

    recommend_pods(cpu)

    for cpu in predicted_cpu

]

# ==========================================
# Save Prediction CSV
# ==========================================

prediction_df = pd.DataFrame({

    "ActualCPU": actual_cpu,

    "PredictedCPU": predicted_cpu,

    "RecommendedPods": recommended_pods

})

prediction_df.to_csv(

    os.path.join(

        OUTPUT_FOLDER,

        "predicted_load.csv"

    ),

    index=False

)

print("Prediction CSV Saved")

# ==========================================
# Final Summary
# ==========================================

print("\n===========================================")
print("LSTM TRAINING COMPLETED SUCCESSFULLY")
print("===========================================")

print(f"Dataset Samples       : {len(df)}")

print(f"Training Samples      : {len(X_train)}")

print(f"Testing Samples       : {len(X_test)}")

print(f"Best MAE              : {mae:.2f}")

print(f"Best RMSE             : {rmse:.2f}")

print("\nGenerated Files:")

print("-------------------------------------------")

print("Model")
print("ml/models/lstm_model.keras")

print("\nScaler")
print("ml/models/scaler.save")

print("\nTraining Graph")
print("ml/graphs/training_loss.png")

print("\nPrediction Graph")
print("ml/graphs/prediction_graph.png")

print("\nPrediction CSV")
print("ml/outputs/predicted_load.csv")

print("\nProject AI Module Completed Successfully")

print("===========================================")