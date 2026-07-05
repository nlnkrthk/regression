# Energy Predictor

This project uses machine learning to predict appliance energy usage from a household energy dataset.

## What this project does
- Loads the dataset from the data folder.
- Explores the data to understand its shape, missing values, and patterns.
- Prepares the data for training by cleaning it and creating useful time-based features.
- Splits the data into train, validation, and test sets.
- Trains and compares several regression models.
- Saves the trained models in the models folder.

## Notebook summary

### 1. Energy predictor notebook
This notebook is mainly for data exploration and preparation.
It includes:
- loading the dataset
- checking the data size and missing values
- viewing the first rows of the data
- plotting the target variable
- checking data types and basic statistics
- converting the date column into useful features such as hour, day, month, and weekday
- checking correlations between features
- removing the duplicate or unnecessary column
- splitting the data into training, validation, and testing sets
- scaling the input features

### 2. Training notebook
This notebook focuses on model training and evaluation.
It includes:
- loading the cleaned dataset
- splitting the data into train, validation, and test sets
- scaling the data
- training linear regression
- training Ridge and Lasso regression
- tuning the models with grid search
- training decision tree and random forest models
- comparing model performance using MAE, MSE, RMSE, and R-squared
- saving the best models to the models folder

## Project structure
- data/energydata_complete.csv: the dataset used for training
- notebooks/energypredictor.ipynb: data exploration and preparation
- notebooks/train.ipynb: model training and evaluation
- models/: trained model files

## How to run
1. Install the required packages:
   pip install -r requirements.txt
2. Open the notebooks in Jupyter Notebook or VS Code.
3. Run the cells in order.
4. The trained models will be saved automatically in the models folder.

## Main libraries used
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- joblib
