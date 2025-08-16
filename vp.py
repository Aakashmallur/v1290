import pgzrun
import random

TITLE="Quiz master"

WIDTH=870

HEIGHT=650

marquee_box=Rect((0,0),(880,80))
question_box=Rect((20,100),(650,150))

timer_box=Rect((700,100),(150,150))
answer_boxes=[
Rect((50,220),(300,150)),
Rect((470,220),(300,150)),
Rect((50,340),(300,150)),
Rect((470,340),(300,150))]
skip_box=Rect((700,280),(150,150))

scrore=0
time_left=25
question_file_name="questions.txt"
marquee_message=""
is_game_over=False

questions=[]
current_question=[]
question_index=0



marquee_text="Welcome to the Quiz Master! Press 's' to start the game."
marquee_x=WIDTH


# def draw():

#     global marquee_message
#     screen.clear()
#     screen.fill(color="white")
#     screen.draw.filled_rect(marquee_box, "white")
#     screen.draw.filled_rect(question_box, "navy blue")
#     screen.draw.filled_rect(timer_box, "dark green")
#     screen.draw.filled_rect(skip_box, "pink")


# loding the quetion

def load_questions(filename="questions.txt"):
      global questions
      with open(filename,"r") as file:
        for line in file:
            parts=line.strip().split(",")
            if len(parts)==6:
                questions.append(parts)
      random.shuffle(questions)
#get the next question
def next_question():
     global current_question, question_index, time_left, is_game_over
     if question_index <len(questions):
            current_question=questions[question_index]
            question_index+=1
            time_left=15
     else:
        is_game_over=True
def draw():
    screen.clear()
    screen.fill("black")
    #marqee
    screen.draw.filled_rect(marquee_box, "white")
    screen.draw.marquee_text(marquee_message,(marquee_x,15),color="white",fontsize=30)
    #question box
    screen.draw.filled_rect(question_box, "navy blue")
    screen.draw.text(current_question[0],question_box,color="white",fontsize=30)
    for i, box in enumerate(answer_boxes):
     screen.draw.filled_rect(box,"dark orange")
     screen.draw.text(current_question[i+1], box, color="black")
    #timer box
    screen.draw.filled_rect(timer_box,"purple")
    screen.draw.text(str(time_left),timer_box, color="white")
    screen.draw.filled_rect(skip_box,"darkgreen")
    screen.draw.text("Skip",skip_box,color="white")
def update():
   global marquee_x
   marquee_x-=2
   if marquee_x +600 <0:
        marquee_x=WIDTH
def update_timer():
  global time_left, is_game_over
  if not is_game_over:
    if time_left >0:
        time_left -=1
    else:
        next_question()
def on_mouse_down(pos):
    global score
    if is_game_over:
        return
    for i, box in enumerate(answer_boxes):
        if box.collidepoint(pos):
            if current_question[i+1]==current_question[5]:
                score +=1
                next_question()
            else:
                score -=1
                next_question()
                return
    if skip_box.collidepoint(pos):
        score -=1
        next_question()

load_questions()
next_question()
clock.schedule_interval(update_timer, 1.0)





    

    

pgzrun.go()