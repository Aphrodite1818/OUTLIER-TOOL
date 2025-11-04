##----------------------------Z-SCORE OUTLIER SPOTTING TOOL----------------------------------------------#
import pandas as pd
import numpy as np
from scipy.stats import zscore

class Z_Score:
    def __init__(self, data_frame):
        self.data_frame = data_frame

    #-------METHOD-------#
    def spot_outlier(self, threshold=3):
        for column in self.data_frame.columns:
            if self.data_frame[column].dtype != 'object':
                col_data = self.data_frame[column].dropna()

                #-----------CALCULATING Z-SCORE----------#
                z_scores = np.abs(zscore(col_data))

                #----------------------------------------#
                outlier_mask = z_scores > threshold
                outliers = col_data[outlier_mask]

                print(f"\nColumn: {column}")
                print(f"Mean: {col_data.mean()}, Std: {col_data.std()}")
                print(f"Z-score threshold: {threshold}")
                
                if not outliers.empty:
                    print(f"Outliers detected:\n{outliers}")
                else:
                    print("No outliers found.")
            else:
                print(f"\nColumn: {column} — skipped (non-numeric)")


#----------------------------------------DESIGNED BY APHRODITE1818---------------------------------------#
