from matchpredictor.matchresults.result import Fixture, Outcome
from matchpredictor.predictors.predictor import Prediction, Predictor


class AlphabetPredictor(Predictor):
    def predict(self, fixture: Fixture) -> Prediction:
        if fixture.home_team.name < fixture.away_team.name:
            return Prediction(Outcome.HOME)

        return Prediction(Outcome.AWAY)
