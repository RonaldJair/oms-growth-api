import pandas as pd

class CSVLoader:

    @staticmethod
    def load_csv(file_path):

        df = pd.read_csv(file_path)

        return df