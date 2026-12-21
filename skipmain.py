'''Skipmain module The main module of the application'''

import keyboard

from levels.johnny_at_home import johnny_at_home_dialogs
from levels.johnny_drinks import johnny_drinks_dialogs

speakers = ["Jennie", "Johnny"]
speaker = ""
index = 0
story = True
freeplay = False # It has to be True for production and further developement cause the character is on the map in the beginning
current_level = 1 # zero means freeplay

levels = {
  0: "free",
  1: johnny_at_home_dialogs,
  2: johnny_drinks_dialogs
}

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
  global current_level
  for dialog in levels[current_level]:
    set_speaker()
    if story:
      print(f"{speaker}: {dialog}")
      input("Next...")
    else:
      print(f"{speaker}: {dialog}")
  current_level += 1 
      
def skip_story():
  global story
  story = False
  start_story()
  
def continue_story():
  global story
  story = True
  start_story()

# def enter_freeplay():
#   global freeplay
#   freeplay = True
  
# def choose_place():
#   pass # I'm going to add new places to here
#        # we need a map actually

keyboard.add_hotkey("c", continue_story)
keyboard.add_hotkey("s", skip_story)
# keyboard.add_hotkey("f", enter_freeplay)

while True:
  keyboard.wait()