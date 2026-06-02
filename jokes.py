import random as rand

jokes_list = ["What do you call a joke that isn’t funny? A sentence", 
              "What band was better than The Cure? Prevention!",
              "Why does Snoop Dogg use an umbrella? Fo drizzle",
              "What’s the best part about teamwork? Someone else to blame",
              "What do you call stealing ideas from many? Research",
              "What do you call 12 people doing the work of one? A committee"
              "What’s the problem with unemployment jokes? None of them work",
              "Why did the can crusher quit his job? Because it was soda pressing",
              "Why is a doctor always calm? Because she has a lot of patients",
              "Why did the taxi driver get fired? Passengers didn’t like it when he went the extra mile",
              "What do you call a factory that manufactures products that are fine? A satis-factory"]

#Randomly choose index of joke
N = len(jokes_list)
joke_num = rand.randrange(N)

#Print randomly chosen joke
print(f"{jokes_list[joke_num]}")
