from enum import Enum

'''
references: 
https://www.geeksforgeeks.org/dsa/stable-marriage-problem/
'''

class Quarter(Enum):
    FALL = 0
    WINTER = 1
    SPRING = 2

class Slot(dict):
    id: any # integer, but None while undetermined...maybe just an integer
    slot: bool

def pref(apps, a, s, s1):
    for i in range(len(apps[a])):
        if apps[a][i] == s:
            return True
        if apps[a][i] == s1:
            return False
    return False

'''
For director, producer, or actor conferrals, input
the preferences for individual slots. If for new mems,
input boards. 
**new mem fucntionality does not work**

Params:
slots - slot matrix
apps - applicant matrix

returns slot-app matches
'''
def match(slots, apps):
    slotLen = len(slots) # how many slots
    freeSlots = [True] * slotLen # has the slot been matched
    slotMatch = [-1] * slotLen # slot matches
    appMatch = [-1] * len(apps) # applicant matches
    count = [0] * slotLen # how many proposals has each slot made

    freeCount = slotLen
    s = 0 # slot index
    a = 0 # applicant index

    while freeCount > 0:
        if s < slotLen and freeSlots[s]: 
            # slot = slots[s]
            # slotPref = slot["pref"]
            app = slots[s][count[s]] # next pref'd applicant
            count[s] += 1

            if appMatch[a] == -1: # applicant is unmatched:
                appMatch[a] = s
                slotMatch[s] = a
                freeSlots[s] = False
                freeCount -= 1
            else:
                s1 = appMatch[a]
                
                if pref(apps, a, s, s1):
                    appMatch[a] = s
                    slotMatch[s] = a

                    freeSlots[s] = False
                    freeSlots[s1] = True

        else:
            print("slot with id {} either does not exist or is already matched".format(s))
    
count = []
applicants = []
slots = []
invAppPrefs = []

exSlot = {
    "id": 0,
    "slot": True,
    "board": "JTE",
    "pref": [],
    "match": None,
    "name": "Song Cycle",
    "quarter": Quarter.FALL,
    "primary": False 
}

exApp = {
    "name": "Bethany Cho",
    "dropped": False,
    "pref": [],
    "secondaryIfPrimary": False,
    "primaryMatch": None,
    "secondaryMatch": None
}
