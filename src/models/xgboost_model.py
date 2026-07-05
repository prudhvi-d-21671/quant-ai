from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score

from xgboost import XGBClassifier


class XGBoostModel:

    def __init__(self):

        self.model = XGBClassifier(

            n_estimators=300,

            max_depth=6,

            learning_rate=0.05,

            random_state=42,

            eval_metric="logloss",

        )

    def train(
        self,
        X_train,
        y_train,
    ):

        self.model.fit(
            X_train,
            y_train,
        )

    def predict(
        self,
        X,
    ):

        return self.model.predict(X)

    def evaluate(
        self,
        X_test,
        y_test,
    ):

        prediction = self.predict(
            X_test
        )

        metrics = {

            "accuracy": float(
                accuracy_score(
                    y_test,
                    prediction,
                )
            ),

            "precision": float(
                precision_score(
                    y_test,
                    prediction,
                )
            ),

            "recall": float(
                recall_score(
                    y_test,
                    prediction,
                )
            ),

            "f1": float(
                f1_score(
                    y_test,
                    prediction,
                )
            ),

        }

        return metrics