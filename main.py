import random

# defining our balls as a list
balls = ['Blue', 'Red', 'Green']

# "flipping" coins randomly by picking a random ball
result = random.choice(balls)

# Finding the probability of picking a Red ball
pro = balls.count('Red') / len(balls)
print("Probability of Picking Red Ball is:", pro)

# checking if red ball was picked
if result == 'Red':
    print("Red Ball was Picked")
else:
    print("Better Luck Next Time")

# defining a function for the experiment
def pick_ball_experiment():
    result = random.choice(balls)
    if result == 'Red':
        return "Red Ball was Picked"
    else:
        return "Better Luck Next Time"

# running the experiment
res = pick_ball_experiment()
print(res)
