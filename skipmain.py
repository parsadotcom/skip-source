'''Skipmain module The main module of the applications'''
# from time import sleep
import keyboard

dialogs = [
  "Hello Jannie",
  "Hello, Johnny. How are you doing?",
  "I'm find, just dilly-dallying around...",
  "You look suspicious! What's going on for real?",
  "Hmmm nothing, how you doing?",
  "Don't fool me Johnny, I know something's going on around here."
]

speakers = ["Jannie", "Johnny"]
speaker = ""
index = 0
story = True

def switch_speaker(index):
  global speaker
  speaker = speakers[index]

def set_speaker():  
  global index
  switch_speaker(index)
  if index == 0:
    index = 1
  elif index == 1:
    index = 0    

def start_story():  
  for dialog in dialogs:
    set_speaker()
    if story:
      print(f"{speaker}: {dialog}")
      input("Next...")
    else:
      print(f"{speaker}: {dialog}")
      
def skip_story():
  global story
  story = False
  start_story()
  
def continue_story():
  global story
  story = True
  start_story()


keyboard.add_hotkey("c", continue_story)
keyboard.add_hotkey("s", skip_story)

while True:
  keyboard.wait()