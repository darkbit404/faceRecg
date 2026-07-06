# Importing the libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import cv2
import os
import random

# Import tensorflow dependencies
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Layer, Conv2D, Dense, MaxPooling2D, Flatten
import tensorflow as tf

# Avoid OOM errors by setting GPU Memory Consumption Growth
gpus = tf.config.experimental.list_physical_devices('GPU')

if len(gpus) > 0:
    for gpu in gpus:
        tf.config.experimental.set_memory_growth(gpu, True)
        print("GPU memory growth set to True for GPU:", gpu)
else:
    print("No GPU found, running on CPU")

