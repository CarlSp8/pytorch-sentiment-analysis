
# Install dependencies as needed:
# pip install kagglehub[pandas-datasets]
import kagglehub
from kagglehub import KaggleDatasetAdapter

# Set the path to the file you'd like to load
# You can choose other files like 'ForumTopics.csv', 'Kernels.csv', 'Users.csv', etc.
file_path = "ForumMessages.csv"

# Load the latest version
# Note: load_dataset is being deprecated in favor of dataset_load, but sticking to user snippet style for now.
try:
    df = kagglehub.load_dataset(
      KaggleDatasetAdapter.PANDAS,
      "kaggle/meta-kaggle",
      file_path,
      # Provide any additional arguments like
      # sql_query or pandas_kwargs. See the
      # documenation for more information:
      # https://github.com/Kaggle/kagglehub/blob/main/README.md#kaggledatasetadapterpandas
    )

    print("First 5 records:", df.head())
except Exception as e:
    print(f"Failed to load dataset: {e}")
