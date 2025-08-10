import os

dir (os)

import pandas as pd

# Now you can use pd to read the CSV file
dataset = pd.read_csv('txt.csv')

dataset

y = dataset['marks']  # Or 'Marks', depending on actual name


y

x = dataset['hrs']
  

x 

from sklearn.linear_model import LinearRegression

brain = LinearRegression()

import numpy as np
from sklearn.linear_model import LinearRegression  # Assuming 'brain' is a LinearRegression model

# Reshape the input arrays to 2D
hrs = np.array([7, 8, 3, 5]).reshape(-1, 1)  # Convert to 2D array with shape (4, 1)
marks = np.array([70, 80, 30, 50]).reshape(-1, 1)  # Target variable can remain 1D

# Create and fit the model
brain = LinearRegression()
brain.fit(hrs, marks)

brain.predict([[6]])

brain.coef_

import matplotlib.pyplot as plt

hrs = [7, 8, 3, 5]
marks = [70, 80, 30, 50]  
plt.scatter(hrs, marks)
plt.xlabel('hours')
plt.ylabel('marks')
plt.plot(hrs,marks)
plt.show()  
