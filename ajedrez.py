import tkinter as tk

class ChessGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Ajedrez en Python")
        self.selected = None

        # Definir tablero inicial
        self.board = [
            ["♜","♞","♝","♛","♚","♝","♞","♜"],
            ["♟"]*8,
            ["·"]*8,
            ["·"]*8,
            ["·"]*8,
            ["·"]*8,
            ["♙"]*8,
            ["♖","♘","♗","♕","♔","♗","♘","♖"]
        ]

        # Crear botones para cada casilla
        self.buttons = [[None for _ in range(8)] for _ in range(8)]
        for i in range(8):
            for j in range(8):
                btn = tk.Button(root, text=self.board[i][j], font=("Arial", 24),
                                width=3, height=1,
                                bg=self.get_color(i, j),
                                command=lambda r=i, c=j: self.on_click(r, c))
                btn.grid(row=i, column=j)
                self.buttons[i][j] = btn

    def get_color(self, i, j):
        """Alternar colores del tablero"""
        return "#5E5B5B" if (i + j) % 2 == 0 else "#FFFFFF"

    def is_path_clear(self, start, end):
        """Verifica si no hay piezas en el camino (para torre, alfil, reina)."""
        i0, j0 = start
        i1, j1 = end
        di = (i1 - i0) and ((i1 - i0)//abs(i1 - i0))
        dj = (j1 - j0) and ((j1 - j0)//abs(j1 - j0))

        i, j = i0 + di, j0 + dj
        while (i, j) != (i1, j1):
            if self.board[i][j] != "·":
                return False
            i += di
            j += dj
        return True

    def is_valid_move(self, piece, start, end):
        i0, j0 = start
        i1, j1 = end
        di, dj = i1 - i0, j1 - j0

        # Evitar que se quede en la misma casilla
        if (i0, j0) == (i1, j1):
            return False

        # Peón blanco
        if piece == "♙":
            if j0 == j1 and self.board[i1][j1] == "·":
                if di == -1:  # Avanza 1
                    return True
                if i0 == 6 and di == -2 and self.board[i0-1][j0] == "·":
                    return True
            if abs(dj) == 1 and di == -1 and self.board[i1][j1] != "·":
                return True
            return False

        # Peón negro
        if piece == "♟":
            if j0 == j1 and self.board[i1][j1] == "·":
                if di == 1:
                    return True
                if i0 == 1 and di == 2 and self.board[i0+1][j0] == "·":
                    return True
            if abs(dj) == 1 and di == 1 and self.board[i1][j1] != "·":
                return True
            return False

        # Torre
        if piece in ["♖", "♜"]:
            if i0 == i1 or j0 == j1:
                return self.is_path_clear(start, end)
            return False

        # Caballo
        if piece in ["♘", "♞"]:
            return (abs(di), abs(dj)) in [(2, 1), (1, 2)]

        # Alfil
        if piece in ["♗", "♝"]:
            if abs(di) == abs(dj):
                return self.is_path_clear(start, end)
            return False

        # Reina
        if piece in ["♕", "♛"]:
            if abs(di) == abs(dj) or i0 == i1 or j0 == j1:
                return self.is_path_clear(start, end)
            return False

        # Rey
        if piece in ["♔", "♚"]:
            return abs(di) <= 1 and abs(dj) <= 1

        return False

    def on_click(self, i, j):
        if self.selected is None:
            # Selecciona una pieza
            if self.board[i][j] != "·":
                self.selected = (i, j)
                self.buttons[i][j].config(bg="yellow")
        else:
            i0, j0 = self.selected
            piece = self.board[i0][j0]

            if self.is_valid_move(piece, (i0, j0), (i, j)):
                # Movimiento válido
                self.board[i][j] = piece
                self.board[i0][j0] = "·"
                self.buttons[i][j].config(text=piece)
                self.buttons[i0][j0].config(text="·")

            # Restaurar color
            self.buttons[i0][j0].config(bg=self.get_color(i0, j0))
            self.buttons[i][j].config(bg=self.get_color(i, j))

            self.selected = None


# -------------------------
# MAIN
# -------------------------
if __name__ == "__main__":
    root = tk.Tk()
    gui = ChessGUI(root)
    root.mainloop()