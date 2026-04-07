# Authors: John Hershey
# Date: 2025-02-03
# Professor: Dr. Zhongxiu Yang
# Class: CMSC 453-S26
# Description: code for importing dataset from
# https://www.kaggle.com/datasets/ericsims/world-cheese-awards-worlds-cheesiest-dataset/code
# example code is from said website

#direct download

#import kagglehub

# Download latest version
#path = kagglehub.dataset_download("ericsims/world-cheese-awards-worlds-cheesiest-dataset")

#print("Path to dataset files:", path)

# API access

# Install dependencies as needed:
# pip install kagglehub[pandas-datasets]
#import kagglehub
#from kagglehub import KaggleDatasetAdapter

# Set the path to the file you'd like to load
#file_path = ""

# Load the latest version
#df = kagglehub.load_dataset(
#  KaggleDatasetAdapter.PANDAS,
#  "ericsims/world-cheese-awards-worlds-cheesiest-dataset",
#  file_path,
  # Provide any additional arguments like 
  # sql_query or pandas_kwargs. See the 
  # documenation for more information:
  # https://github.com/Kaggle/kagglehub/blob/main/README.md#kaggledatasetadapterpandas
#)

#print("First 5 records:", df.head())