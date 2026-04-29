
class TennisGame1:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        elif player_name == self.player2_name:
            self.player2_score += 1

    def score(self):
        player1_name = self.player1_name
        player2_name = self.player2_name
        player1_score = self.player1_score
        player2_score = self.player2_score

        scores_dict = {
            0: "Love",
            1: "Fifteen",
            2: "Thirty",
            3: "Forty",
        }

        def leading():
            return player1_name if player1_score > player2_score else player2_name

        if player1_score == player2_score:
            return str(scores_dict[player1_score]) + "-All" if player1_score < 3 else "Deuce"
        elif player1_score >= 4 or player2_score >= 4:
            leading_player = str(leading())
            score_diff = abs(player1_score - player2_score)
            if score_diff == 1:
                return "Advantage " + leading_player
            elif score_diff > 1:
                return "Win for " + leading_player
        else:
            return str(scores_dict[player1_score]) + "-" + str(scores_dict[player2_score])
