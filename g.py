import random
import string
from tkinter import *

def tiktactoe():
    again = True 
    while again:
        again= False
        try:
            print("TIC TAC TOE GAME\n")
            n=0
            while n not in (1,2):
                n = int(input("enter 1 for player vs player or 2 for player vs computer"))
            if n == 1:
                count = 0
                player_first = True
                print("first player : X")
                print("second player : O")
                table = [[" "," "," "],[" "," "," "],[" "," "," "]]
                while(count < 9):
                    x = int(input("enter the ligne (1-3)"))
                    y = int(input("enter the column(1-3)"))
                    while  x>3 or x<1 or  y>3 or y<1 or table[x-1][y-1] != " " :
                        print("square already used!")
                        x = int(input("enter the ligne (1-3)"))
                        y = int(input("enter the column(1-3)"))
                    if player_first :
                        table[x-1][y-1]="X"
                        player_first = False
                    else :
                            table[x-1][y-1]="O"
                            player_first = True
                    
                    for i in range(3):
                        for j in range(3):
                            print(f"|{table[i][j]} ",end=" ")
                        print("|\n")
                    winner=""
                    for row in table:
                        if row[0] == row[1] == row[2] != " ":
                            winner = row[0]

                    for col in range(3):
                        if table[0][col] == table[1][col] == table[2][col] != " ":
                            winner = table[0][col]

                    if table[0][0] == table[1][1] == table[2][2] != " ":
                        winner = table[0][0]

                    if table[0][2] == table[1][1] == table[2][0] != " ":
                        winner = table[0][2]
                    if winner == "X":
                        print("winner is first player (X)")
                        break
                    elif winner == "O":
                        print("winner is second player (O)")
                        break
                    count+=1
                if winner=="":
                    print("Draw")
            else:
                count = 0
                choice = ""
                while choice not in ("y","n"):
                    choice = input("you want to choose who goes first ?(y,n)")
                if choice == "y":
                    ch =""
                    while ch not in ("p","c"):
                        ch = input("player goes first ?(p) , computer goes first (c)")
                    if ch == "p":
                        rand = 0
                    else :
                        rand =1
                else :
                    rand = random.randint(0,1)
                player_first = False
                if rand == 0 :
                    print("player first : X , Computer : O")
                    player_first = True
                else:
                    print("Computer first : X , player : O")
                table = [[" "," "," "],[" "," "," "],[" "," "," "]]
                while(count < 9):
                    if(rand == 0):
                        x = int(input("enter the ligne (1-3)"))
                        y = int(input("enter the column(1-3)"))
                        while  x>3 or x<1 or y>3 or y<1 or table[x-1][y-1] != " "  :
                            print("square already used!")
                            x = int(input("enter the ligne (1-3)"))
                            y = int(input("enter the column(1-3)"))
                        if player_first :
                            table[x-1][y-1]="X"
                        else :
                            table[x-1][y-1]="O"
                        rand =1
                    else :
                        x = random.randint(0,2)
                        y = random.randint(0,2)
                        while table[x][y] != " " :
                            x = random.randint(0,2)
                            y = random.randint(0,2)
                        if not player_first :
                            table[x][y]="X"
                        else :
                            table[x][y]="O"
                        rand =0
                    
                    for i in range(3):
                        for j in range(3):
                            print(f"|{table[i][j]} ",end=" ")
                        print("|\n")
                    winner=""
                    for row in table:
                        if row[0] == row[1] == row[2] != " ":
                            winner = row[0]

                    for col in range(3):
                        if table[0][col] == table[1][col] == table[2][col] != " ":
                            winner = table[0][col]

                    if table[0][0] == table[1][1] == table[2][2] != " ":
                        winner = table[0][0]

                    if table[0][2] == table[1][1] == table[2][0] != " ":
                        winner = table[0][2]
                    if winner == "X":
                        if player_first:
                            print("winner is player (X)")
                        else:
                            print("winner is computer (X)")
                        break
                    elif winner == "O":
                        if not player_first:
                            print("winner is player (O)")
                        else:
                            print("winner is computer (O)")
                        break
                    count+=1
                if winner=="":
                    print("Draw")
        except Exception as e :
            print("error in the game :",e)

        r = input("Restart ? (y/n)")
        while r not in ("y","n"):
            print("choice unavailable!!")
            r = input("Restart ? (y/n)")
        if r=="y":
            again = True

def sudoko():
    table = [[{} for _ in range(9)] for _ in range(9)]
    for k in range(0,9):
        for l in range(0,9):
            table[k][l]={"value":None,"toucheable":True,"wrong":False}
    r = random.randint(9,64)
    count = 0
    while count < r:
        i = random.randint(0,8)
        j = random.randint(0,8)
        while table[i][j]['value'] != None:
            i = random.randint(0,8)
            j = random.randint(0,8)
        table[i][j]['value']=random.randint(1,9)
        val = table[i][j]['value']
        for k in range(0,9):
            if table[i][k]['value']==val and k!=j:
                table[i][j]['wrong']=True
                break
        for k in range(0,9):
            if table[k][j]['value']==val and k!=i:
                table[i][j]['wrong']=True
                break
        t=0
        while table[i][j]['wrong'] and t<9:
            table[i][j]['wrong']=False
            table[i][j]['value']=random.randint(1,9)
            t+=1
            val = table[i][j]['value']
            for k in range(0,9):
                if table[i][k]['value']==val and k!=j:
                    table[i][j]['wrong']=True
                    break
            for k in range(0,9):
                if table[k][j]['value']==val and k!=i:
                    table[i][j]['wrong']=True
                    break
            box_x = (i // 3) * 3
            box_y = (j // 3) * 3
            for x in range(box_x, box_x + 3):
                for y in range(box_y, box_y + 3):
                    if table[x][y]['value'] == val and (x, y) != (i, j):
                        table[i][j]['wrong'] = True
                        break
                if table[i][j]['wrong'] == True:
                    break
        table[i][j]['toucheable']=False
        count+=1
    ended = False
    while not ended:
        for k in range(0,9):
            for l in range(0,9):
                if table[k][l]['wrong'] == False:
                    print(f"| {table[k][l]['value'] if table[k][l]['value'] is not None else ' '}",end=" ")
                else:
                    print(f"| \033[31m{table[k][l]['value']}\033[0m",end=" ")
            print("|\n")
        i = int(input("enter the line (0,8)"))
        j = int(input("enter the column (0,8)"))
        val = int(input("enter the value(1,9)"))
        while val>9 or val<1:
            print("choice unavailable!!")
            val = int(input("enter the value(1,9)"))
        while i < 0 or i > 8 or j < 0 or j > 8 or not table[i][j]['toucheable']:
            print("choice unavailable!!")
            i = int(input("enter the line (0,8)"))
            j = int(input("enter the column (0,8)"))
            val = int(input("enter the value(1,9)"))
            while val>9 or val<1:
                val = int(input("enter the value(1,9)"))
        table[i][j]['value']=val
        table[i][j]["wrong"] = False
        for k in range(0,9):
            if table[i][k]['value']==val and k!=j:
                table[i][j]['wrong']=True
                break
        for k in range(0,9):
            if table[k][j]['value']==val and k!=i:
                table[i][j]['wrong']=True
                break
        box_x = (i // 3) * 3
        box_y = (j // 3) * 3
        for x in range(box_x, box_x + 3):
            for y in range(box_y, box_y + 3):
                if table[x][y]['value'] == val and (x, y) != (i, j):
                    table[i][j]['wrong'] = True
                    break
                if table[i][j]['wrong'] == True:
                    break
                

        ended=True
        for k in range(0,9):
            for l in range(0,9):
                if table[k][l]['wrong']==True or table[k][l]['value']==None:
                    ended=False
    print("game ended")
    for k in range(0,9):
            for l in range(0,9):
                if table[k][l]['wrong'] == False:
                    print(f"| {table[k][l]['value'] if table[k][l]['value'] is not None else ' '}",end=" ")
                else:
                    print(f"| \033[31m{table[k][l]['value']}\033[0m",end=" ")
            print("|\n")

def rock_paper_scissors():
    again = True
    while again:
        again = False
        win = False
        Draw = False
        print("Rock Papier Scissors")
        table = ["Rock","Papier","Scissors"]
        choice=input("Enter your Choice (R:Rock , P:Papier , S:Scissors)").upper()
        com = random.choice(table)
        while choice not in ("R","P","S"):
            print("choice unavailable!!")
            choice=input("Enter your Choice (R:Rock , P:Papier , S:Scissors)")
        if choice == "R":
            choice="Rock"
            if com =="Scissors":
                win = True
            elif com == "Rock":
                Draw = True
        if choice == "S":
            choice="Scissors"
            if com =="Scissors":
                Draw = True
            elif com == "Papier":
                win = True
        if choice == "P":
            choice ="Papier"
            if com =="Rock":
                win = True
            elif com == "Papier":
                Draw = True
        
        print(f"Your choice : {choice} , Computer choice : {com} ")
        if Draw:
            print("The game is a draw ")
        elif win:
            print("You Won!!!!!!!!!!!!!!!!")
        else:
            print("You Lost :(")

        r = input("Restart ? (y/n)")
        while r not in ("y","n"):
            print("choice unavailable!!")
            r = input("Restart ? (y/n)")
        if r=="y":
            again = True

def snake():
    GAME_WIDTH = 700
    GAME_HEIGHT = 700
    SPEED = 50
    SPACE_SIZE = 50
    BODY_PARTS = 3
    SNAKE_COLOR = "#00FF00"
    FOOD_COLOR = "#FFFFFF"
    BACKGROUND_COLOR = "#000000"


    class Snake:

        def __init__(self):
            self.body_size = BODY_PARTS
            self.coordinates = []
            self.squares = []

            for i in range(0, BODY_PARTS):
                self.coordinates.append([0, 0])

            for x, y in self.coordinates:
                square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
                self.squares.append(square)


    class Food:

        def __init__(self):

            x = random.randint(0, (GAME_WIDTH / SPACE_SIZE)-1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT / SPACE_SIZE) - 1) * SPACE_SIZE

            self.coordinates = [x, y]

            canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")

    def next_turn(snake, food):

        x, y = snake.coordinates[0]

        if direction == "up":
            y -= SPACE_SIZE
        elif direction == "down":
            y += SPACE_SIZE
        elif direction == "left":
            x -= SPACE_SIZE
        elif direction == "right":
            x += SPACE_SIZE

        snake.coordinates.insert(0, (x, y))

        square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)

        snake.squares.insert(0, square)

        if x == food.coordinates[0] and y == food.coordinates[1]:

            global score

            score += 1

            label.config(text="Score:{}".format(score))

            canvas.delete("food")

            food = Food()

        else:

            del snake.coordinates[-1]

            canvas.delete(snake.squares[-1])

            del snake.squares[-1]

        if check_collisions(snake):
            game_over()

        else:
            window.after(SPEED, next_turn, snake, food)


    def change_direction(new_direction):

        global direction

        if new_direction == 'left':
            if direction != 'right':
                direction = new_direction
        elif new_direction == 'right':
            if direction != 'left':
                direction = new_direction
        elif new_direction == 'up':
            if direction != 'down':
                direction = new_direction
        elif new_direction == 'down':
            if direction != 'up':
                direction = new_direction


    def check_collisions(snake):

        x, y = snake.coordinates[0]

        if x < 0 or x >= GAME_WIDTH:
            return True
        elif y < 0 or y >= GAME_HEIGHT:
            return True

        for body_part in snake.coordinates[1:]:
            if x == body_part[0] and y == body_part[1]:
                return True

        return False


    def game_over():

        canvas.delete(ALL)
        canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2,
                        font=('consolas',70), text="GAME OVER", fill="red", tag="gameover")


    window = Tk()
    window.title("Snake game")
    window.resizable(False, False)

    score = 0
    direction = 'down'

    label = Label(window, text="Score:{}".format(score), font=('consolas', 40))
    label.pack()

    canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
    canvas.pack()

    window.update()

    window_width = window.winfo_width()
    window_height = window.winfo_height()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = int((screen_width/2) - (window_width/2))
    y = int((screen_height/2) - (window_height/2))

    window.geometry(f"{window_width}x{window_height}+{x}+{y}")

    window.bind('<Left>', lambda event: change_direction('left'))
    window.bind('<Right>', lambda event: change_direction('right'))
    window.bind('<Up>', lambda event: change_direction('up'))
    window.bind('<Down>', lambda event: change_direction('down'))

    snake = Snake()
    food = Food()

    next_turn(snake, food)

    window.mainloop()

def guess_the_numbers():
    again = True
    while again:
        again  = False
        resign = False
        count=1
        print("guess the number ")
        limit = int(input("enter the limit of numbers"))
        number = random.randint(1,limit)
        print("the computer is choosing a number")
        guess = int(input("guess :"))
        while guess != number:
            print("Wrong choice ")
            rev = input("Resign ? (y/n)")
            while rev not in ("y","n"):
                print("choice unavailable!!")
                rev = input("Resign ? (y/n)")
            if rev == "n":
                guess = int(input("guess again :"))
                count+=1
            else:
                resign = True
                break
        if resign == False:
            print("You Won!!!!!!!!!!")
        print(f"The Number was {number} , you tried {count} times")
        r = input("Restart ? (y/n)")
        while r not in ("y","n"):
            print("choice unavailable!!")
            r = input("Restart ? (y/n)")
        if r=="y":
            again = True


while True:
    choice = int(input("Choose a game :\n 1:TikTacToe \n 2:Sudoko \n 3:RockPaperScissors \n 4:Snake \n 5:GuessTheNumber \n"))
    again = False
    if choice == 1:
        tiktactoe()
    elif choice == 2:
        sudoko()
    elif choice == 3:
        rock_paper_scissors()
    elif choice == 4:
        snake()
    elif choice == 5:
        guess_the_numbers()
    else:
        print("choice unavailable!!")
    