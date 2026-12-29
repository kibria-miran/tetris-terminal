import random
import unittest

from tetris import COLS, EMPTY, Game, Piece, ROWS


class TestTetris(unittest.TestCase):
    def setUp(self):
        self.game = Game(random.Random(42))

    def test_board_initialization(self):
        self.assertEqual(len(self.game.board), ROWS)
        self.assertTrue(all(len(row) == COLS for row in self.game.board))
        self.assertTrue(all(cell == EMPTY for row in self.game.board for cell in row))

    def test_movement_and_boundaries(self):
        self.game.piece = Piece("O")
        self.game.piece.x = 0
        self.assertFalse(self.game.try_move(-1, 0))
        self.assertEqual(self.game.piece.x, 0)

        self.game.piece.x = COLS - 2
        self.assertFalse(self.game.try_move(1, 0))
        self.assertEqual(self.game.piece.x, COLS - 2)

        self.game.piece.y = ROWS - 2
        self.assertFalse(self.game.try_move(0, 1))
        self.assertEqual(self.game.piece.y, ROWS - 2)

    def test_rotation_and_wall_kick(self):
        self.game.piece = Piece("I")
        # Vertical I piece at right wall
        self.assertTrue(self.game.try_rotate())
        self.game.piece.x = COLS - 2
        # Rotating horizontal should wall-kick left so it stays in bounds
        self.assertTrue(self.game.try_rotate())
        for _, cx in Piece.cells(self.game.piece.shape, self.game.piece.x, self.game.piece.y):
            self.assertGreaterEqual(cx, 0)
            self.assertLess(cx, COLS)

    def test_line_clearing(self):
        # Fill bottom two rows, leave one partial row above
        self.game.board[ROWS - 1] = ["I"] * COLS
        self.game.board[ROWS - 2] = ["O"] * COLS
        self.game.board[ROWS - 3][0] = "T"

        self.game.clear_lines()
        self.assertEqual(self.game.lines, 2)
        self.assertEqual(self.game.score, 300)
        self.assertEqual(self.game.board[ROWS - 1][0], "T")
        self.assertTrue(all(cell == EMPTY for cell in self.game.board[0]))

    def test_game_over_detection(self):
        # Block top spawn area
        self.game.board[0] = ["I"] * COLS
        self.game.spawn()
        self.assertTrue(self.game.over)


if __name__ == "__main__":
    unittest.main()
