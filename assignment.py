
# Exercise 1 - Linear queue
LinearQueue = []
LinearHead = -1
LinearTail = -1

for x in range(8):
    LinearQueue.append("")


def LinearEnqueue(Name):
    global LinearQueue, LinearHead, LinearTail

    if LinearTail == 7:
        return False

    LinearTail = LinearTail + 1
    LinearQueue[LinearTail] = Name

    if LinearHead == -1:
        LinearHead = 0

    return True


def LinearDequeue():
    global LinearQueue, LinearHead, LinearTail

    if LinearHead == -1 or LinearHead > LinearTail:
        return ""

    Name = LinearQueue[LinearHead]
    LinearHead = LinearHead + 1

    return Name


def LinearCount():
    if LinearHead == -1 or LinearHead > LinearTail:
        return 0

    return LinearTail - LinearHead + 1


# Exercise 2 - Circular queue
CircularQueue = []
CircularHead = -1
CircularTail = -1
NumberItems = 0

for x in range(5):
    CircularQueue.append("")


def CircularEnqueue(Name):
    global CircularQueue, CircularHead, CircularTail, NumberItems

    if NumberItems == 5:
        return False

    if NumberItems == 0:
        CircularHead = 0
        CircularTail = 0
    else:
        CircularTail = CircularTail + 1

        if CircularTail == 5:
            CircularTail = 0

    CircularQueue[CircularTail] = Name
    NumberItems = NumberItems + 1

    return True


def CircularDequeue():
    global CircularQueue, CircularHead, CircularTail, NumberItems

    if NumberItems == 0:
        return ""

    Name = CircularQueue[CircularHead]
    CircularQueue[CircularHead] = ""

    CircularHead = CircularHead + 1

    if CircularHead == 5:
        CircularHead = 0

    NumberItems = NumberItems - 1

    if NumberItems == 0:
        CircularHead = -1
        CircularTail = -1

    return Name


def GetItem(Position):
    if Position < 0 or Position >= NumberItems:
        return ""

    Index = CircularHead + Position

    if Index >= 5:
        Index = Index - 5

    return CircularQueue[Index]


# Exercise 3 - The bank
def Arrive(Name):
    if NumberItems < 5:
        CircularEnqueue(Name)
        return "inside"
    else:
        if LinearEnqueue(Name):
            return "outside"
        else:
            return "full"


def Serve():
    if NumberItems == 0:
        return ""

    Name = CircularDequeue()

    if LinearCount() > 0:
        NextName = LinearDequeue()
        CircularEnqueue(NextName)

    return Name
