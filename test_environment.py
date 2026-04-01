"""
Test script to verify the environment is correctly set up
"""
import sys
print("Python version:", sys.version)

import tensorflow as tf
print("TensorFlow version:", tf.__version__)

import keras
print("Keras version:", keras.__version__)

import foolbox
print("Foolbox version:", foolbox.__version__)

import cleverhans
print("CleverHans version:", cleverhans.__version__)

import numpy as np
print("NumPy version:", np.__version__)

import scipy
print("SciPy version:", scipy.__version__)

import sklearn
print("Scikit-learn version:", sklearn.__version__)

print("\n✓ All dependencies are correctly installed!")
print("\nEnvironment is ready for 'Attack as Defense' experiments.")
