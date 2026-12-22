import random
challange=[
    "SPEAK IN ENGLISH FOR TWO MINUTES",
    "WRITE A PARAGRAPH ABOUT TECHNOLOGY",
    "DO 15 PUSHUPS",
    "LEARN FIVE NEW ENGLISH WORDS",
    "DESCRIBE YOUR FAVOURITE MOVIE OR SERIES IN ENGLISH",
    "SOLVE A MATHAMETICAL PROBLEM",
    "WRITE A SHORT STORY",
    "EXPLAIN HOW PYTHON WORKS",
    "READ SOMETHING FOR 10 MINUTES",
    "MAKE SOMEONE LAUGH"
]
reward=[
    "YOU ARE LENGEND TODAY",
    "YOU UNLOCK GOLDEN TODAY",
    "YOU DESERVE A CUP OF TEA",
    "YOU ARE OFFICALLY UNSTOPABLE",
    "YOUR LUCK IS EXTRAORDINARY",
    "YOU CAN EAT SMALL PIECE OF CHOCOLATE",
    "YOU GET 10 MINTES TO SCROLL INSTAGRAM",
    "SO NOW YOU CAN TAKE REST TODAY",
    "NOW YOU CAN WATCH A MOVIE",
    "VISIT SOMETHING NEW"
]
mood=[
    "MYSTERIOUS MODD",
    "LEGENDARY MOOD",
    "UNPREDICTABLE MOOD",
    "FEARLESS MOOD",
    "INTELLEGEND MOOD"
]
def generate_mystery():
    a=random.choice(challange)
    b=random.choice(reward)
    c=random.choice(mood)
    print("your challange:",a)
    print("===============================================")
    print("your reward:",b)
    print("===============================================")
    print("your mood:",c)
    return challange,reward,mood