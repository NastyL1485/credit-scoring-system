# import json
# from pathlib import Path

# import joblib
# import pandas as pd


# BASE_DIR = Path(__file__).resolve().parents[1]
# PROJECT_DIR = BASE_DIR.parent

# MODEL_PATH = BASE_DIR / "ml" / "model_artifacts" / "final_model_pipeline.pkl"
# THRESHOLD_PATH = BASE_DIR / "ml" / "model_artifacts" / "final_threshold.json"


# class MLService:
#     def __init__(self):
#         self.model = joblib.load(MODEL_PATH)

#         with open(THRESHOLD_PATH, "r", encoding="utf-8") as file:
#             config = json.load(file)

#         self.threshold = float(config["threshold"])

#     @staticmethod
#     def yes_no_to_int(value: str) -> int:
#         if value == "Yes":
#             return 1
#         if value == "No":
#             return 0
#         raise ValueError("Значение должно быть 'Yes' или 'No'")

#     def prepare_input(self, data: dict) -> pd.DataFrame:
#         row = {
#             "Age": data["age"],
#             "Income": data["income"],
#             "LoanAmount": data["loan_amount"],
#             "MonthsEmployed": data["months_employed"],
#             "NumCreditLines": data["num_credit_lines"],
#             "InterestRate": data["interest_rate"],
#             "LoanTerm": data["loan_term"],
#             "DTIRatio": data["dti_ratio"],
#             "Education": data["education"],
#             "EmploymentType": data["employment_type"],
#             "MaritalStatus": data["marital_status"],
#             "HasMortgage": self.yes_no_to_int(data["has_mortgage"]),
#             "HasDependents": self.yes_no_to_int(data["has_dependents"]),
#             "LoanPurpose": data["loan_purpose"],
#             "HasCoSigner": self.yes_no_to_int(data["has_cosigner"]),
#         }

#         return pd.DataFrame([row])

#     @staticmethod
#     def get_risk_category(pd_value: float) -> str:
#         if pd_value < 0.30:
#             return "Низкий риск"
#         if pd_value < 0.65:
#             return "Средний риск"
#         return "Высокий риск"

#     @staticmethod
#     def get_decision(predicted_class: int) -> str:
#         if predicted_class == 1:
#             return "Отказать"
#         return "Одобрить"

#     def predict(self, data: dict) -> dict:
#         input_df = self.prepare_input(data)

#         pd_value = float(self.model.predict_proba(input_df)[:, 1][0])
#         predicted_class = int(pd_value >= self.threshold)

#         return {
#             "pd": round(pd_value, 6),
#             "threshold": self.threshold,
#             "predicted_class": predicted_class,
#             "risk_category": self.get_risk_category(pd_value),
#             "decision": self.get_decision(predicted_class),
#         }


# ml_service = MLService()

















from pathlib import Path

import joblib
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "ml" / "model_artifacts" / "final_model_with_probability_calibration.pkl"

# Бизнес-порог по откалиброванной PD.
# В ВКР мы выбрали 0.15 как компромисс:
# одобряется 73.54% заявок, дефолтность среди одобренных 6.44%.
BUSINESS_PD_THRESHOLD = 0.15


class MLService:
    def __init__(self):
        artifacts = joblib.load(MODEL_PATH)

        self.model = artifacts["final_model"]
        self.sigmoid_calibrator = artifacts["sigmoid_calibrator"]
        self.isotonic_calibrator = artifacts["isotonic_calibrator"]
        self.best_calibration_method = artifacts["best_calibration_method"]
        self.technical_classification_threshold = float(
            artifacts["technical_classification_threshold"]
        )

        self.business_pd_threshold = BUSINESS_PD_THRESHOLD

        print("Loaded calibrated model")
        print("Best calibration method:", self.best_calibration_method)
        print("Technical classification threshold:", self.technical_classification_threshold)
        print("Business PD threshold:", self.business_pd_threshold)

    @staticmethod
    def yes_no_to_int(value: str) -> int:
        if value == "Yes":
            return 1
        if value == "No":
            return 0
        raise ValueError("Значение должно быть 'Yes' или 'No'")

    @staticmethod
    def safe_logit(p, eps=1e-6):
        """
        Sigmoid-калибратор в ноутбуке обучался не на самом raw_score,
        а на logit(raw_score), поэтому здесь повторяем то же преобразование.
        """
        p = np.clip(p, eps, 1 - eps)
        return np.log(p / (1 - p))

    def prepare_input(self, data: dict) -> pd.DataFrame:
        row = {
            "Age": data["age"],
            "Income": data["income"],
            "LoanAmount": data["loan_amount"],
            "MonthsEmployed": data["months_employed"],
            "NumCreditLines": data["num_credit_lines"],
            "InterestRate": data["interest_rate"],
            "LoanTerm": data["loan_term"],
            "DTIRatio": data["dti_ratio"],
            "Education": data["education"],
            "EmploymentType": data["employment_type"],
            "MaritalStatus": data["marital_status"],
            "HasMortgage": self.yes_no_to_int(data["has_mortgage"]),
            "HasDependents": self.yes_no_to_int(data["has_dependents"]),
            "LoanPurpose": data["loan_purpose"],
            "HasCoSigner": self.yes_no_to_int(data["has_cosigner"]),
        }

        return pd.DataFrame([row])

    def calibrate_pd(self, raw_score: float) -> float:
        """
        Преобразует исходный скор XGBoost в откалиброванную PD.
        """
        if self.best_calibration_method == "После калибровки: sigmoid":
            calibrated_pd = self.sigmoid_calibrator.predict_proba(
                self.safe_logit(np.array([raw_score])).reshape(-1, 1)
            )[0, 1]

        elif self.best_calibration_method == "После калибровки: isotonic":
            calibrated_pd = self.isotonic_calibrator.transform(
                np.array([raw_score])
            )[0]

        else:
            calibrated_pd = raw_score

        return float(calibrated_pd)

    @staticmethod
    def get_risk_category(pd_value: float) -> str:
        """
        Категории уже строим по откалиброванной PD, а не по старому score.
        """
        if pd_value < 0.05:
            return "Низкий риск"
        if pd_value < 0.15:
            return "Умеренный риск"
        if pd_value < 0.30:
            return "Повышенный риск"
        return "Высокий риск"

    @staticmethod
    def get_decision(predicted_class: int) -> str:
        if predicted_class == 1:
            return "Отказать / дополнительная проверка"
        return "Одобрить"

    def predict(self, data: dict) -> dict:
        input_df = self.prepare_input(data)

        # 1. Исходный скор модели XGBoost
        raw_score = float(self.model.predict_proba(input_df)[:, 1][0])

        # 2. Откалиброванная вероятность дефолта
        pd_value = self.calibrate_pd(raw_score)

        # 3. Бизнес-решение по PD-порогу, а не по техническому порогу 0.65
        predicted_class = int(pd_value >= self.business_pd_threshold)

        return {
            "pd": round(pd_value, 6),
            "threshold": self.business_pd_threshold,
            "predicted_class": predicted_class,
            "risk_category": self.get_risk_category(pd_value),
            "decision": self.get_decision(predicted_class),
        }


ml_service = MLService()