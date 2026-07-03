from typing import Dict, Iterable

from matchpredictor.matchresults.result import Fixture, Outcome, Result, Team
from matchpredictor.predictors.predictor import Prediction, Predictor


class GoalDifferenceTable:
    def __init__(self) -> None:
        self.goal_differences: Dict[str, int] = {}

    def goal_difference_for(self, team: Team) -> int:
        return self.goal_differences.get(team.name, 0)

    def record_result(self, result: Result) -> None:
        home_team = result.fixture.home_team.name
        away_team = result.fixture.away_team.name
        margin = result.home_goals - result.away_goals

        self.goal_differences[home_team] = self.goal_differences.get(home_team, 0) + margin
        self.goal_differences[away_team] = self.goal_differences.get(away_team, 0) - margin


class GoalDifferencePredictor(Predictor):
    def __init__(self, table: GoalDifferenceTable) -> None:
        self.table = table

    def predict(self, fixture: Fixture) -> Prediction:
        home_difference = self.table.goal_difference_for(fixture.home_team)
        away_difference = self.table.goal_difference_for(fixture.away_team)

        if home_difference >= away_difference:
            return Prediction(Outcome.HOME)

        return Prediction(Outcome.AWAY)


def train_goal_difference_predictor(results: Iterable[Result]) -> Predictor:
    table = GoalDifferenceTable()

    for result in results:
        table.record_result(result)

    return GoalDifferencePredictor(table)
