class ZScoreCalculator:

    @staticmethod
    def interpolate(
        value,
        lower_value,
        upper_value,
        lower_z,
        upper_z
    ):

        fraction = (
            (value - lower_value)
            /
            (upper_value - lower_value)
        )

        return lower_z + (
            fraction *
            (upper_z - lower_z)
        )

    @staticmethod
    def calculate_from_row(
        value,
        row
    ):

        z_points = [
            (-3, row["zm3"]),
            (-2, row["zm2"]),
            (-1, row["zm1"]),
            (0, row["z0"]),
            (1, row["z1"]),
            (2, row["z2"]),
            (3, row["z3"])
        ]

        if value < z_points[0][1]:

            return {
                "z_score": None,
                "classification": "< -3"
            }

        if value > z_points[-1][1]:

            return {
                "z_score": None,
                "classification": "> +3"
            }

        for i in range(len(z_points) - 1):

            lower_z, lower_value = z_points[i]
            upper_z, upper_value = z_points[i + 1]

            if lower_value <= value <= upper_value:

                z_score = round(
                    ZScoreCalculator.interpolate(
                        value,
                        lower_value,
                        upper_value,
                        lower_z,
                        upper_z
                    ),
                    2
                )

                return {
                    "z_score": z_score,
                    "classification": "within_range"
                }

        return {
            "z_score": None,
            "classification": "not_found"
        }