import os
import random
import wx

from game_logic import MOVES, determine_winner
turns = 0
computer_score = 0
player_score = 0
draw = 0
game_finished = False
def music(path=None):
    """Play optional looping music when RPS_MUSIC_PATH points to a valid file."""
    if not path or not os.path.isfile(path):
        return
    try:
        import pygame
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        pygame.mixer.music.load(path)
        pygame.mixer.music.play(-1)
    except Exception as exc:
        print(f"Optional music could not be started: {exc}")


def stop_music():
    """Stop optional music if pygame was initialized for this game."""
    try:
        import pygame
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
    except Exception:
        pass


def voice(event, voice_index=0):
    """Use optional text-to-speech without making it a requirement to run the game."""
    try:
        import pyttsx3
        engine = pyttsx3.init()
        voices = engine.getProperty("voices") or []
        if voices:
            safe_index = min(max(voice_index, 0), len(voices) - 1)
            engine.setProperty("voice", voices[safe_index].id)
        engine.say(event)
        engine.runAndWait()
    except Exception as exc:
        print(f"Optional text-to-speech is unavailable: {exc}")


def on_start(event):
    title.Destroy()
    start_btn.Destroy()
    intro1="Welcome, Challenger! 👋\n\nYou have stepped into the Arena of Three Powers — Rock, Paper, and Scissors.\nFor years, this arena has been guarded by the undefeated champion: Phantom Fist 👊🏾, \na super-intelligent bot built from millions of strategy simulations.\n\nPhantom Fist scans your moves, predicts your patterns, and adapts with\n lightning speed. ⚡\n"
    intro = wx.StaticText(start_panel, label=intro1, pos=(25,180)) 
    voice(intro1,0)
    intro2 ="But today… it faces YOU.\n\nWill you outsmart the machine?  \nWill intuition defeat calculation?  \nOnly one way to find out.\n\nChoose your move — Rock 🪨, Paper 📄, or Scissors ✂️ — and let the duel begin!"
    wx.CallLater(10000, intro.SetLabel, "But today… it faces YOU.\n\nWill you outsmart the machine?  \nWill intuition defeat calculation?  \nOnly one way to find out.\n\nChoose your move — Rock 🪨, Paper 📄, or Scissors ✂️ — and let the duel begin!")
    voice(intro2,1)
    intro.SetForegroundColour("#0a3b0c")
    next_btn=wx.Button(start_panel, label="Next", pos=(350, 450),size=(100,30))
    
    next_btn.SetBackgroundColour("#bac095")
    next_btn.Bind(wx.EVT_BUTTON, start_game)

def start_game(event):
    start_panel.Hide()
    panel1.Show()

def rules(event):
    wx.MessageBox("Rock beats Scissors\nScissors beats Paper\nPaper beats Rock", "Rules")

def handle_move(player_move):
    """Run one round, update the score and finish after the final round."""
    global turns, computer_score, player_score, draw

    player_name = name_input.GetValue().strip() or "Player"
    try:
        turns_max = int(turns_input.GetValue())
    except ValueError:
        wx.MessageBox("Enter a valid positive number of rounds.", "Invalid rounds")
        return

    if turns_max <= 0:
        wx.MessageBox("The number of rounds must be greater than zero.", "Invalid rounds")
        return

    if turns >= turns_max:
        end_game(player_name)
        return

    computer_move = random.choice(MOVES)
    result = determine_winner(player_move, computer_move)

    if result == "draw":
        outcome = "It's a draw."
        draw += 1
    elif result == "player":
        outcome = "You won this round!"
        player_score += 1
    else:
        outcome = "Phantom Fist won this round."
        computer_score += 1

    turns += 1
    label.SetLabel(
        f"{player_name}'s choice: {player_move.title()}    "
        f"Phantom Fist's choice: {computer_move.title()}\n\n{outcome}"
    )
    Score.SetLabel(
        f"Round: {turns}/{turns_max}\n"
        f"{player_name}: {player_score}    "
        f"Computer: {computer_score}    Draws: {draw}"
    )

    name_input.Disable()
    turns_input.Disable()

    if turns >= turns_max:
        end_game(player_name)


def on_clickr(event):
    handle_move("rock")


def on_clickp(event):
    handle_move("paper")


def on_clicks(event):
    handle_move("scissors")


def end_game(player_name):
    global game_finished

    if game_finished:
        return

    game_finished = True
    rockbtn.Disable()
    paperbtn.Disable()
    scizzorbtn.Disable()

    Score.SetLabel(
        f"Final score\n{player_name}: {player_score}\n"
        f"Computer: {computer_score}\nDraws: {draw}"
    )

    # Audio is optional and only runs when RPS_MUSIC_PATH is configured.
    music(os.environ.get("RPS_MUSIC_PATH"))

    play_againbtn.Show()
    exitbtn.Show()
    panel1.Layout()

    if player_score == computer_score:
        wx.MessageBox("The game is a tie!", "Final result")
    elif player_score > computer_score:
        wx.MessageBox("You won! Congratulations!", "Final result")
    else:
        wx.MessageBox("The computer won this time.", "Final result")


def on_play_again(event):
    global turns, computer_score, player_score, draw, game_finished

    turns = 0
    computer_score = 0
    player_score = 0
    draw = 0
    game_finished = False
    stop_music()

    label.SetLabel("Choose Rock, Paper or Scissors to begin.")
    Score.SetLabel("")
    name_input.Enable()
    turns_input.Enable()
    rockbtn.Enable()
    paperbtn.Enable()
    scizzorbtn.Enable()

    play_againbtn.Hide()
    exitbtn.Hide()
    panel1.Layout()


def on_exit(event):
    frame.Close()

app = wx.App()
frame = wx.Frame(None, title="Rock, Paper, Scissors", size=(519, 642))

start_panel = wx.Panel(frame, size=(500,600), pos=(0,0))
start_panel.SetBackgroundColour("#cfda8d")
title = wx.StaticText(start_panel, label="Rock, Paper, Scissors", pos=(120,180))
title.SetFont(wx.Font(22, wx.FONTFAMILY_SWISS, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD))
title.SetForegroundColour("#0a3b0c")
start_btn = wx.Button(start_panel, label="Start Game", pos=(190,260), size=(120,40))
start_btn.SetBackgroundColour("#bac095")
start_btn.Bind(wx.EVT_BUTTON, on_start)
rules_btn = wx.Button(start_panel, label="Rules", pos=(380,500))
rules_btn.SetBackgroundColour("#bac095")
rules_btn.Bind(wx.EVT_BUTTON, rules)

panel1 = wx.Panel(frame, size=(500, 600))
panel1.SetBackgroundColour("#d4de95")

panel2 = wx.Panel(frame, size=(500, 13), pos=(0, 0))
panel2.SetBackgroundColour("#636b2f")

panel3 = wx.Panel(frame, size=(500, 13), pos=(0, 590))
panel3.SetBackgroundColour("#636b2f")

panel4 = wx.Panel(frame, size=(13, 600), pos=(0, 0))
panel4.SetBackgroundColour("#636b2f")   

panel5 = wx.Panel(frame, size=(13, 600), pos=(490, 0))
panel5.SetBackgroundColour("#636b2f")

panel1.Hide()

name_label = wx.StaticText(panel1, label="Enter Your Name:", pos=(50, 30))
name_input = wx.TextCtrl(panel1, pos=(50, 60), size=(200, 25))
name_input.SetBackgroundColour("#bac095")

turns_label = wx.StaticText(panel1, label="Enter Number of Turns:", pos=(50, 100))
turns_input = wx.TextCtrl(panel1, pos=(50, 130), size=(200, 25))
turns_input.SetBackgroundColour("#bac095")

rockbtn = wx.Button(panel1, label="Rock", pos=(50, 190),size=(100,30))
rockbtn.SetBackgroundColour("#755E34C1")
paperbtn = wx.Button(panel1, label="Paper", pos=(200, 190),size=(100,30))
paperbtn.SetBackgroundColour("#dadfbc")
scizzorbtn = wx.Button(panel1, label="Scissors", pos=(350, 190),size=(100,30))
scizzorbtn.SetBackgroundColour("#8491ac")
seperator = wx.StaticText(panel1, label="---------------------------------------------------------------------------------------------", pos=(14, 250))

label = wx.StaticText(panel1, label="Choose Rock, Paper or Scissors to begin.", pos=(50, 280))

seperator = wx.StaticText(panel1, label="---------------------------------------------------------------------------------------------", pos=(14, 350))
rockbtn.Bind(wx.EVT_BUTTON, on_clickr)
paperbtn.Bind(wx.EVT_BUTTON, on_clickp)
scizzorbtn.Bind(wx.EVT_BUTTON, on_clicks)

Scorei = wx.StaticText(panel1, label="SCOREBOARD", pos=(50, 370))
Score = wx.StaticText(panel1, label="", pos=(50, 400))

play_againbtn = wx.Button(panel1, label="Play Again", pos=(200, 520))
play_againbtn.SetBackgroundColour("#bac095")
play_againbtn.Bind(wx.EVT_BUTTON, on_play_again)
play_againbtn.Hide()

exitbtn = wx.Button(panel1, label="Exit", pos=(320, 520))
exitbtn.SetBackgroundColour("#bac095")
exitbtn.Bind(wx.EVT_BUTTON, on_exit)
exitbtn.Hide()
frame.Show()
app.MainLoop()

