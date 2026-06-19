from app.data_loader.csv_loader import CSVLoader
from app.services.zscore_calculator import ZScoreCalculator
from app.services.classification_service import ClassificationService

class GrowthService:

    def get_wfa_file(self, sex):

        if sex == "M":
            return "app/data/wfa/peso_edad_nino.csv"

        return "app/data/wfa/peso_edad_nina.csv"
    def get_hfa_file(self, sex, age_months):

        if age_months < 24:

            if sex == "M":
                return "app/data/hfa/longitud_edad_nino.csv"

            return "app/data/hfa/longitud_edad_nina.csv"

        else:

            if sex == "M":
                return "app/data/hfa/talla_nino.csv"

            return "app/data/hfa/talla_nina.csv"

    def calculate_wfa(self, data):

        csv_file = self.get_wfa_file(
            data.sex
        )

        df = CSVLoader.load_csv(
            csv_file
        )

        row = df[
            df["months"] == data.age_months
        ]

        row = row.iloc[0]
        weight = data.weight_kg

        calculated_z = (
            ZScoreCalculator.calculate_from_row(
                weight,
                row
            )
        )

        return {
            "file_used": csv_file,
            "weight": weight,
            "z_score": calculated_z["z_score"],
            "range_status": calculated_z["classification"],
            "classification": ClassificationService.classify_wfa(
                calculated_z["z_score"],
                calculated_z["classification"]
             )
        }

    def calculate_hfa(self, data):

        csv_file = self.get_hfa_file(
            data.sex,
            data.age_months
        )

        df = CSVLoader.load_csv(
            csv_file
        )

        row = df[
            df["months"] == data.age_months
        ]

        row = row.iloc[0]

        height = data.height_cm

        calculated_z = (
            ZScoreCalculator.calculate_from_row(
                height,
                row
            )
        )

        return {
            "file_used": csv_file,
            "height": height,
            "z_score": calculated_z["z_score"],
            "range_status": calculated_z["classification"],
            "classification": ClassificationService.classify_hfa(
                calculated_z["z_score"],
                calculated_z["classification"]
            )
        }

    def calculate(self, data):

        wfa_result = self.calculate_wfa(
            data
        )

        hfa_result = self.calculate_hfa(
            data
        )

        wfh_result = self.calculate_wfh(
            data
        )

        return {
            "weight_for_age": wfa_result,
            "height_for_age": hfa_result,
            "weight_for_height": wfh_result
        }

    def get_nearest_row(
        self,
        df,
        column_name,
        value
    ):

        idx = (
            df[column_name]
            .sub(value)
            .abs()
            .idxmin()
        )

        return df.loc[idx]

    def get_wfh_file(
        self,
        sex,
        age_months
    ):

        if age_months < 24:

            if sex == "M":
                return (
                    "app/data/wfh/peso_long_nino.csv",
                    "length_cm"
                )

            return (
                "app/data/wfh/peso_long_nina.csv",
                "length_cm"
            )

        else:

            if sex == "M":
                return (
                    "app/data/wfh/peso_talla_nino.csv",
                    "height_cm"
                )

            return (
                "app/data/wfh/peso_talla_nina.csv",
                "height_cm"
            )

    def calculate_wfh(self, data):

        csv_file, column_name = (
            self.get_wfh_file(
                data.sex,
                data.age_months
            )
        )

        df = CSVLoader.load_csv(
            csv_file
        )

        row = self.get_nearest_row(
            df,
            column_name,
            data.height_cm
        )

        weight = data.weight_kg

        calculated_z = (
            ZScoreCalculator.calculate_from_row(
                weight,
                row
            )
        )

        return {
            "file_used": csv_file,
            "reference_height": row[column_name],
            "weight": weight,
            "z_score": calculated_z["z_score"],
            "range_status": calculated_z["classification"],
            "classification": ClassificationService.classify_wfh(
                calculated_z["z_score"],
                calculated_z["classification"]
            )
        }