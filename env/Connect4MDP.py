"""
Connect4 MDP Environment
5 columns x 4 rows board
Players drop pieces from top - they fall to the lowest available position
"""

class Connect4:
    def __init__(self):
        """
        Connect4 environment:
        - 4 rows x 5 columns board
        - 2 players (1 and 2)
        - Goal: connect 4 pieces in a row (horizontal, vertical, or diagonal)

        State convention (IMPORTANT):
        state = (board_as_tuples..., current_player)
        where current_player is the player to move in this state.
        """
        # Reduced board to shrink state space
        self.rows = 4
        self.columns = 5
        self.board = [[0 for _ in range(self.columns)] for _ in range(self.rows)]
        self.current_player = 1

    def reset(self):
        """Reset the board to initial state and return initial state."""
        self.board = [[0 for _ in range(self.columns)] for _ in range(self.rows)]
        self.current_player = 1
        return self._board_to_state()

    def _board_to_state(self):
        """Convert current board + current_player to a hashable state representation."""
        return tuple(tuple(row) for row in self.board) + (self.current_player,)

    def _state_to_board(self, state):
        """Convert a state back to (board, current_player)."""
        board = [list(row) for row in state[:-1]]
        player_to_move = state[-1]
        return board, player_to_move

    def get_current_state(self):
        """Get current state of the game."""
        return self._board_to_state()

    def _check_winner(self, board, player):
        """Check if player has won."""
        # Horizontal
        for row in range(self.rows):
            for col in range(self.columns - 3):
                if all(board[row][col + i] == player for i in range(4)):
                    return True

        # Vertical
        for col in range(self.columns):
            for row in range(self.rows - 3):
                if all(board[row + i][col] == player for i in range(4)):
                    return True

        # Diagonal (positive slope)
        for row in range(self.rows - 3):
            for col in range(self.columns - 3):
                if all(board[row + i][col + i] == player for i in range(4)):
                    return True

        # Diagonal (negative slope)
        for row in range(3, self.rows):
            for col in range(self.columns - 3):
                if all(board[row - i][col + i] == player for i in range(4)):
                    return True

        return False

    def is_terminal(self, state=None):
        """Check if state is terminal (game over)."""
        if state is not None:
            board, _ = self._state_to_board(state)
        else:
            board = self.board

        # Win for any player
        if self._check_winner(board, 1) or self._check_winner(board, 2):
            return True

        # Draw (board full) -> top row full
        if all(board[0][col] != 0 for col in range(self.columns)):
            return True

        return False

    def get_possible_actions(self, state=None):
        """Get list of valid columns where a piece can be dropped."""
        if self.is_terminal(state):
            return []
        
        if state is not None:
            board, _ = self._state_to_board(state)
        else:
            board = self.board

        return [col for col in range(self.columns) if board[0][col] == 0]

    def get_reward(self, state, action, next_state):
        """
        Reward for transition from perspective of the player who acted in `state`.
        With our state convention, the acting player is state[-1] (player_to_move in state).
        """
        board_next, _ = self._state_to_board(next_state)
        board_prev, player_who_moved = self._state_to_board(state)

        # If the player who moved has just made a connect-4 -> win
        if self._check_winner(board_next, player_who_moved):
            return 1.0

        # If draw
        if all(board_next[0][col] != 0 for col in range(self.columns)):
            return 0.0

        # Otherwise game continues
        return 0.0

    def step(self, action):
        """
        Execute action (drop piece in column) for the CURRENT player.
        Returns: (next_state, reward, done, info)

        Contract:
        - reward is for the player who took the action
        - next_state contains the player who is to move next (turn switched)
        """
        state_before = self._board_to_state()  # includes current player-to-move
        player = self.current_player

        # Validate move
        if action not in self.get_possible_actions():
            # Invalid move: end episode with strong penalty
            return state_before, -10.0, True, {"invalid_move": True}

        # Drop piece in chosen column
        for row in range(self.rows - 1, -1, -1):
            if self.board[row][action] == 0:
                self.board[row][action] = player
                break

        # Check terminal AFTER the move
        done = self.is_terminal()

        # Switch player (even if done, we keep state consistent)
        self.current_player = 2 if player == 1 else 1
        next_state = self._board_to_state()

        # Compute reward from perspective of the mover (player in state_before)
        reward = self.get_reward(state_before, action, next_state)

        return next_state, reward, done, {}

    def print_board(self):
        """Print current board state."""
        print("\n " + " ".join(str(i) for i in range(self.columns)))
        for row in self.board:
            print("|" + "|".join("X" if x == 1 else "O" if x == 2 else " " for x in row) + "|")
        print(" " + "-" * (self.columns * 2 - 1))

    def get_winner(self):
        """Get winner if game is over, else None. Returns 0 for draw."""
        if self._check_winner(self.board, 1):
            return 1
        if self._check_winner(self.board, 2):
            return 2
        if all(self.board[0][col] != 0 for col in range(self.columns)):
            return 0  # Draw
        return None  # Game not over
