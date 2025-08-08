import tkinter

def set_tile(row, column):
    global curr_player

    if (game_over):
        return

    if board[row][column]["text"] != "":
        return
    
    board[row][column]["text"] = curr_player

    if curr_player == playerO:
        curr_player = playerX
    else:
        curr_player = playerO
    
    label["text"] = curr_player+"'s turn"

    check_winner()

def check_winner():
    global turns, game_over
    turns += 1

    # Kiểm tra theo hàng (4 hàng)
    for row in range(4):
        # Kiểm tra 3 ô liên tiếp
        for col in range(2):
            if (board[row][col]["text"] == board[row][col+1]["text"] == board[row][col+2]["text"]
                and board[row][col]["text"] != ""):
                label.config(text=board[row][col]["text"]+" is the winner!", foreground=color_yellow)
                for i in range(3):
                    board[row][col+i].config(foreground=color_yellow, background=color_light_gray)
                game_over = True
                return
    
    # Kiểm tra theo cột (5 cột)
    for column in range(5):
        # Kiểm tra 3 ô liên tiếp
        for row in range(2):
            if (board[row][column]["text"] == board[row+1][column]["text"] == board[row+2][column]["text"]
                and board[row][column]["text"] != ""):
                label.config(text=board[row][column]["text"]+" is the winner!", foreground=color_yellow)
                for i in range(3):
                    board[row+i][column].config(foreground=color_yellow, background=color_light_gray)
                game_over = True
                return
    
    # Kiểm tra đường chéo chính (từ trên xuống, trái sang)
    for row in range(2):
        for col in range(3):
            if (board[row][col]["text"] == board[row+1][col+1]["text"] == board[row+2][col+2]["text"]
                and board[row][col]["text"] != ""):
                label.config(text=board[row][col]["text"]+" is the winner!", foreground=color_yellow)
                for i in range(3):
                    board[row+i][col+i].config(foreground=color_yellow, background=color_light_gray)
                game_over = True
                return
    
    # Kiểm tra đường chéo phụ (từ trên xuống, phải sang)
    for row in range(2):
        for col in range(2, 5):
            if (board[row][col]["text"] == board[row+1][col-1]["text"] == board[row+2][col-2]["text"]
                and board[row][col]["text"] != ""):
                label.config(text=board[row][col]["text"]+" is the winner!", foreground=color_yellow)
                for i in range(3):
                    board[row+i][col-i].config(foreground=color_yellow, background=color_light_gray)
                game_over = True
                return
    
    # Hòa
    if (turns == 20):
        game_over = True
        label.config(text="Tie!", foreground=color_yellow)


def new_game():
    global turns, game_over

    turns = 0
    game_over = False
    
    label.config(text=curr_player+"'s turn", foreground="white")

    for row in range(4):
        for column in range(5):
            board[row][column].config(text="", foreground=color_blue, background=color_gray)


# Cài đặt trò chơi
playerX = "X"
playerO = "O"
curr_player = playerX
board = [[0 for _ in range(5)] for _ in range(4)]  # Tạo ma trận 4x5 = 20 ô

color_blue = "#4584b6"
color_yellow = "#ffde57"
color_gray = "#343434"
color_light_gray = "#646464"

turns = 0
game_over = False

# Cài đặt cửa sổ
window = tkinter.Tk()
window.title("Tic Tac Toe")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text=curr_player+"'s turn", font=("Consolas", 20), background=color_gray,
                      foreground="white")
label.grid(row=0, column=0, columnspan=5, sticky="we")

# Tạo 20 ô vuông (4 hàng, 5 cột)
for row in range(4):
    for column in range(5):
        board[row][column] = tkinter.Button(frame, text="", font=("Consolas", 50, "bold"),
                                            background=color_gray, foreground=color_blue, width=4, height=1,
                                            command=lambda row=row, column=column: set_tile(row, column))
        board[row][column].grid(row=row+1, column=column)

button = tkinter.Button(frame, text="restart", font=("Consolas", 20), background=color_gray,
                        foreground="white", command=new_game)
button.grid(row=5, column=0, columnspan=5, sticky="we")

frame.pack()

# Căn giữa cửa sổ
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()