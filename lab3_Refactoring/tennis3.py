class TennisGame3:
    def __init__(self, player1_name, player2_name):
        self.p1_name = player1_name
        self.p2_name = player2_name
        self.p1_score = 0
        self.p2_score = 0

    def won_point(self, n):
        if n == "player1":
            self.p1_score += 1
        else:
            self.p2_score += 1

    def score(self):
        p1_name = self.p1_name
        p2_name = self.p2_name
        p1_score = self.p1_score
        p2_score = self.p2_score

        if (p1_score < 4 and p2_score < 4) and (p1_score + p2_score < 6):
            scores_dict = ["Love", "Fifteen", "Thirty", "Forty"]
            score_text = [p1_score]
            return score_text + "-All" if (p1_score == p2_score) else score_text + "-" + [p2_score]
        else:
            if p1_score == p2_score:
                return "Deuce"
            score_text = p1_name if p1_score > p2_score else p2_name
            return (
                "Advantage " + score_text
                if ((p1_score - p2_score) * (p1_score - p2_score) == 1)
                else "Win for " + score_text
            )
