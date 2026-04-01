import os
os.environ['TF_FORCE_GPU_ALLOW_GROWTH'] = 'true'

import tensorflow as tf
from tensorflow.keras.models import load_model
import numpy as np

print("Testing GPU with model prediction...")

config = tf.ConfigProto()
config.gpu_options.allow_growth = True
session = tf.Session(config=config)
tf.keras.backend.set_session(session)

print("Loading model...")
model = load_model('attack-as-detection/data/model_mnist.h5')

print("Creating test data...")
x_test = np.random.rand(100, 28, 28, 1).astype(np.float32)

print("Running prediction...")
result = model.predict(x_test, verbose=1)

print("Prediction shape:", result.shape)
print("GPU test completed successfully!")
