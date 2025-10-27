import sys
import random
from PyQt5.QtWidgets import QApplication, QGridLayout, QLineEdit, QWidget, QVBoxLayout, QPushButton, QLabel, QMessageBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIntValidator, QColor

class SudokuApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Sudoku')
        self.setGeometry(100, 100, 400, 450)

        layout = QVBoxLayout()
        
        self.gridLayout = QGridLayout()
        self.gridLayout.setSpacing(1)
        
        self.cells = {}
        
        for row in range(9):
            for col in range(9):
                cell = QLineEdit()
                cell.setFixedSize(40, 40)
                cell.setAlignment(Qt.AlignCenter)
                cell.setMaxLength(1)
                cell.setValidator(QIntValidator(1, 9, self))
                cell.textChanged.connect(lambda text, r=row, c=col: self.validate_cell(r, c))
                self.set_cell_style(cell, row, col)
                self.gridLayout.addWidget(cell, row, col)
                self.cells[(row, col)] = cell

        layout.addLayout(self.gridLayout)
        
        self.fill_random_cells()

        self.solveButton = QPushButton('Solve')
        self.solveButton.clicked.connect(self.solve_sudoku)
        layout.addWidget(self.solveButton)

        self.checkButton = QPushButton('Check')
        self.checkButton.clicked.connect(self.check_solution)
        layout.addWidget(self.checkButton)
        
        self.setLayout(layout)

    def set_cell_style(self, cell, row, col):
        base_style = "border: 1px solid black;"
        if row % 3 == 0 and row != 0:
            base_style += "border-top: 2px solid black;"
        if col % 3 == 0 and col != 0:
            base_style += "border-left: 2px solid black;"
        if row % 3 == 2 and row != 8:
            base_style += "border-bottom: 2px solid black;"
        if col % 3 == 2 and col != 8:
            base_style += "border-right: 2px solid black;"
        cell.setStyleSheet(base_style)

    def fill_random_cells(self):
        num_filled = 20  # Number of cells to fill randomly
        while num_filled > 0:
            row = random.randint(0, 8)
            col = random.randint(0, 8)
            if self.cells[(row, col)].text() == "":
                num = random.randint(1, 9)
                if self.is_safe(self.get_board(), row, col, num):
                    self.cells[(row, col)].setText(str(num))
                    num_filled -= 1

    def solve_sudoku(self):
        board = self.get_board()
        if self.solve(board):
            self.display_board(board)
        else:
            print("No solution exists")

    def get_board(self):
        board = []
        for row in range(9):
            row_data = []
            for col in range(9):
                text = self.cells[(row, col)].text()
                if text.isdigit():
                    row_data.append(int(text))
                else:
                    row_data.append(0)
            board.append(row_data)
        return board

    def display_board(self, board):
        for row in range(9):
            for col in range(9):
                self.cells[(row, col)].setText(str(board[row][col]))

    def solve(self, board):
        empty = self.find_empty_location(board)
        if not empty:
            return True
        
        row, col = empty
        for num in range(1, 10):
            if self.is_safe(board, row, col, num):
                board[row][col] = num
                if self.solve(board):
                    return True
                board[row][col] = 0
        return False

    def find_empty_location(self, board):
        for row in range(9):
            for col in range(9):
                if board[row][col] == 0:
                    return (row, col)
        return None

    def is_safe(self, board, row, col, num):
        return self.check_row(board, row, num) and self.check_col(board, col, num) and self.check_box(board, row - row % 3, col - col % 3, num)

    def check_row(self, board, row, num):
        return not any(cell == num for cell in board[row])

    def check_col(self, board, col, num):
        return not any(board[row][col] == num for row in range(9))

    def check_box(self, board, box_start_row, box_start_col, num):
        for row in range(3):
            for col in range(3):
                if board[row + box_start_row][col + box_start_col] == num:
                    return False
        return True

    def validate_cell(self, row, col):
        text = self.cells[(row, col)].text()
        if not text.isdigit():
            return
        
        num = int(text)
        board = self.get_board()
        if not self.is_safe(board, row, col, num):
            self.cells[(row, col)].setStyleSheet("background-color: red;")
        else:
            self.set_cell_style(self.cells[(row, col)], row, col)

    def check_solution(self):
        board = self.get_board()
        if self.solve(board):
            QMessageBox.information(self, 'Correct', 'Congratulations! You solved the Sudoku puzzle correctly.')
        else:
            QMessageBox.critical(self, 'Incorrect', 'There are errors in your solution. Please correct them.')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = SudokuApp()
    ex.show()
    sys.exit(app.exec_())
