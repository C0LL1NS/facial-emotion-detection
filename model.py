# model_training.py
# This file pretends to train a model and saves a fake one for now.

import os
import time

print("Starting fake model training...")
time.sleep(2)  # just to simulate some work

# create a fake model file
with open("face_emotionModel.h5", "w") as f:
    f.write("This is a fake model file for testing.")

print("Model training complete. Saved as face_emotionModel.h5 ✅")
