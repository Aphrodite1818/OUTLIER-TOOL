##--------------------------------INTERQUARTILE RANGE OUTLIER SPOTTING TOOL--------------------------------##
import pandas as pd
import numpy as np

class IQR:
    def __init__(self, data_frame):
        self.data_frame = data_frame

    #-------METHOD-------#
    def spot_outlier(self):
        for column in self.data_frame.columns:
            if self.data_frame[column].dtype != 'object':
                col_data = self.data_frame[column].dropna()

                #---------------INTERQUARTILE RANGE-------------------#
                Q1 = col_data.quantile(0.25)
                Q3 = col_data.quantile(0.75)
                IQR_value = Q3 - Q1

                #---------------------BOUNDS-------------------------------#
                Lower_Boundary = Q1 - 1.5 * IQR_value
                Upper_Boundary = Q3 + 1.5 * IQR_value

                #-----------------------------------SPOTTING THE OUTLIER---------------------------------#
                Outliers = self.data_frame[
                    (self.data_frame[column] < Lower_Boundary) | (self.data_frame[column] > Upper_Boundary)
                ]

                print(f"\nColumn: {column}")
                print(f"Q1 : {Q1}, Q3 : {Q3}, IQR : {IQR_value}")
                print(f"IQR OUTLIERS:\n{Outliers if not Outliers.empty else 'No outliers detected'}")
            else:
                print(f"\nColumn: {column} — skipped (non-numeric)")


#----------------------------------------DESIGNED BY APHRODITE1818---------------------------------------#
