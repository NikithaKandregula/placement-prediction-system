import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#ensure the output directory exists
output_dir = "C:/Users/nikit/PycharmProjects/placement_prediction/outputs/Boxplots_correlation"
os.makedirs(output_dir, exist_ok=True)
#----------------------------------------------
#1. Load placement_predict_50k Dataset
#----------------------------------------------
df = pd.read_csv("C:/Users/nikit/PycharmProjects/placement_prediction/dataset/placement_predict_50K_Raw.csv")
print("Dataset Loaded Successfully. Shape: ", df.shape)
numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()
corr_matrix = df[numerical_cols].corr()
print("\n--- Correlation Matrix ---")
print(corr_matrix)

plt.figure(figsize=(8, 6))
sns.heatmap(
    
)