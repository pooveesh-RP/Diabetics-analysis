import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.layers import (
    Dense,
    Flatten,
    Dropout,
    BatchNormalization,
    GlobalAveragePooling2D,
    RandomFlip,
    RandomRotation,
    RandomZoom,
)
from tensorflow.keras.models import Sequential, Model
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
from sklearn.model_selection import train_test_split
import os
import warnings

# Suppress TensorFlow warnings
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
warnings.filterwarnings("ignore")

print(f"TensorFlow Version: {tf.__version__}")

# --- 1. Configuration ---
IMG_SIZE = 224  # As per your paper 
BATCH_SIZE = 32
EPOCHS = 20  # You can adjust this
BASE_DATA_PATH = "D:\\Diabetic-main\\dataset\\aptos2019-blindness-detection"
TRAIN_CSV = os.path.join(BASE_DATA_PATH, "train.csv")
TRAIN_IMG_PATH = os.path.join(BASE_DATA_PATH, "train_images")
MODEL_OUTPUT_FILE = "cnn_model_best.keras" # The file your app needs


# --- 2. Load Data Labels ---
try:
    df = pd.read_csv(TRAIN_CSV)
    # Add the .png extension to the 'id_code' to get the full filename
    df["filepath"] = df["id_code"].apply(lambda x: os.path.join(TRAIN_IMG_PATH, f"{x}.png"))
    df["diagnosis"] = df["diagnosis"].astype(str)  # Treat labels as categories
    print(f"Loaded {len(df)} image labels from {TRAIN_CSV}")
except FileNotFoundError:
    print(f"Error: Could not find {TRAIN_CSV}")
    print("Please download the APTOS 2019 dataset and place it in 'D:\\Diabetic-main\\dataset\\aptos2019-blindness-detection'")
    exit()

# --- 3. Split Data ---
# Your paper mentions a 70/20/10 split 
# First, split into 70% train and 30% temp (for validation + test)
train_df, temp_df = train_test_split(df, test_size=0.3, stratify=df["diagnosis"], random_state=42)
# Split the 30% temp into 2/3 validation (20%) and 1/3 test (10%)
valid_df, test_df = train_test_split(temp_df, test_size=(1/3), stratify=temp_df["diagnosis"], random_state=42)

print(f"Total images: {len(df)}")
print(f"Training set: {len(train_df)} (~{len(train_df)/len(df)*100:.0f}%)")
print(f"Validation set: {len(valid_df)} (~{len(valid_df)/len(df)*100:.0f}%)")
print(f"Test set: {len(test_df)} (~{len(test_df)/len(df)*100:.0f}%)")


# --- 4. Create Data Generators (tf.data.Dataset) ---
def load_and_preprocess(filepath, label):
    img = tf.io.read_file(filepath)
    img = tf.image.decode_png(img, channels=3)
    img = tf.image.resize(img, [IMG_SIZE, IMG_SIZE])
    img = tf.cast(img, tf.float32) / 255.0  # Normalize to [0, 1]
    
    # Convert string label back to integer
    label = tf.strings.to_number(label, out_type=tf.int32)
    return img, label

def create_dataset(df, shuffle=True):
    ds = tf.data.Dataset.from_tensor_slices((df["filepath"].values, df["diagnosis"].values))
    if shuffle:
        ds = ds.shuffle(buffer_size=len(df))
    ds = ds.map(load_and_preprocess, num_parallel_calls=tf.data.AUTOTUNE)
    ds = ds.batch(BATCH_SIZE)
    ds = ds.prefetch(buffer_size=tf.data.AUTOTUNE)
    return ds

train_ds = create_dataset(train_df)
valid_ds = create_dataset(valid_df, shuffle=False)
test_ds = create_dataset(test_df, shuffle=False)


# --- 5. Define Data Augmentation ---
# As per your paper: random rotation, flipping, and zooming 
data_augmentation = Sequential(
    [
        RandomFlip("horizontal_and_vertical"),
        RandomRotation(0.2),
        RandomZoom(0.2),
    ],
    name="data_augmentation",
)

# --- 6. Build the Model (MobileNetV2) ---
def build_model():
    # Load MobileNetV2, as specified in your paper 
    base_model = MobileNetV2(
        input_shape=(IMG_SIZE, IMG_SIZE, 3),
        include_top=False,  # Do not include the final classification layer
        weights="imagenet",
    )
    
    # Freeze the base model layers
    base_model.trainable = False

    # Create the new model on top
    inputs = keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
    x = data_augmentation(inputs)  # Apply augmentation
    x = base_model(x, training=False)  # Run in inference mode
    x = GlobalAveragePooling2D()(x)
    x = Dropout(0.3)(x)
    x = BatchNormalization()(x)
    x = Dense(128, activation="relu")(x)
    
    # 5 output classes (0-4)
    outputs = Dense(5, activation="softmax")(x)  

    model = Model(inputs, outputs)

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model

model = build_model()
print(model.summary())


# --- 7. Define Callbacks ---
# Save only the best model
checkpoint = ModelCheckpoint(
    MODEL_OUTPUT_FILE,
    monitor="val_accuracy",
    save_best_only=True,
    verbose=1,
)
# Stop if the model stops improving
early_stop = EarlyStopping(
    monitor="val_accuracy",
    patience=5,  # Stop after 5 epochs of no improvement
    restore_best_weights=True,
)


# --- 8. Train the Model ---
print("\n--- Starting Model Training ---")
history = model.fit(
    train_ds,
    epochs=EPOCHS,
    validation_data=valid_ds,
    callbacks=[checkpoint, early_stop],
)

print("\n--- Training Complete ---")


# --- 9. Evaluate on Test Set ---
print(f"\n--- Evaluating on Test Set ---")
test_loss, test_accuracy = model.evaluate(test_ds)
print(f"Test Accuracy: {test_accuracy * 100:.2f}%")
print(f"Test Loss: {test_loss:.4f}")

print(f"\nSuccessfully trained and saved the best model to {MODEL_OUTPUT_FILE}")
print(f"You can now move this file to your main 'D:\\Diabetic-main' folder.")