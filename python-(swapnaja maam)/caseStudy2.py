import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load dataset
crashes=sns.load_dataset("car_crashes")
print(crashes.head())