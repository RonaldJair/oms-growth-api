class ClassificationService:

    @staticmethod
    def classify_wfa(z_score, range_status):

        if range_status == "< -3":
            return "Bajo peso severo"

        if range_status == "> +3":
            return "Peso muy elevado"

        if z_score < -3:
            return "Bajo peso severo"

        if z_score < -2:
            return "Bajo peso"

        if z_score <= 2:
            return "Normal"

        return "Peso elevado"

    @staticmethod
    def classify_hfa(z_score, range_status):

        if range_status == "< -3":
            return "Retraso severo del crecimiento"

        if range_status == "> +3":
            return "Talla muy alta para la edad"

        if z_score < -3:
            return "Retraso severo del crecimiento"

        if z_score < -2:
            return "Retraso del crecimiento"

        return "Normal"

    @staticmethod
    def classify_wfh(z_score, range_status):

        if range_status == "< -3":
            return "Desnutrición aguda severa"

        if range_status == "> +3":
            return "Obesidad"

        if z_score < -3:
            return "Desnutrición aguda severa"

        if z_score < -2:
            return "Desnutrición aguda"

        if z_score <= 1:
            return "Normal"

        if z_score <= 2:
            return "Riesgo de sobrepeso"

        if z_score <= 3:
            return "Sobrepeso"

        return "Obesidad"