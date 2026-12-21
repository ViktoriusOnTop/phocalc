import time
import matplotlib.pyplot as plt

logo = r'''__________.__            __                                 .__               .__          __                
\______   \  |__   ____ |  | __ ____   ____     ____ _____  |  |   ____  __ __|  | _____ _/  |_  ___________ 

 |     ___/  |  \ /  _ \|  |/ // __ \ /    \  _/ ___\\__  \ |  | _/ ___\|  |  \  | \__  \\   __\/  _ \_  __ \
 |    |   |   Y  (  <_> )    <\  ___/|   |  \ \  \___ / __ \|  |_\  \___|  |  /  |__/ __ \|  | (  <_> )  | \/
 |____|   |___|  /\____/|__|_ \\___  >___|  /  \___  >____  /____/\___  >____/|____(____  /__|  \____/|__|   
               \/            \/    \/     \/       \/     \/          \/                \/                   
'''
print(logo)
print("phoken calculator")
print("go to \"https://phantom.hackclub.com/home\", click the ? next "
      "to the december pass and say what the daily spin odds "
      "are of getting the phoken")
print("(example: if it says 1/928, enter 928)")

odds = int(input("daily spin odds: "))

people = 10000
x = input("do you want to calculate based on if everyone in phantom spins? ").lower()
if x == "yes" or x == "y":
    print("in the slack, how many members are in #phantom on slack?")
    print("check in the top right.")
    print("if you are not sure, 7500 is a good estimate")
    print("DO NOT type yur answer with commas or periods etc.")
    print("(example: do not say 7,432, say 7432)")
    people = int(input("people in phantom: "))

print("doing math majik")
print(".")
time.sleep(1)
print("\x1b[1A\x1b[2K..")
time.sleep(1)
print("\x1b[1A\x1b[2K... done")

p_single = 1 / odds
p_lose = 1 - p_single

x_values = list(range(0, people + 1, 100))
if x_values[-1] != people:
    x_values.append(people)

y_values = [(1 - (p_lose ** n)) * 100 for n in x_values]
final_chance = y_values[-1]

print("math calculated :3")
print(f"chance at least one person gets the phoken (high unless low input): {final_chance:.2f}%")

plt.figure(figsize=(10, 5))
plt.plot(x_values, y_values, marker='o', linestyle='-', color='purple')

plt.title(f"phoken drop odds with 1 in {odds} odds")
plt.xlabel("spins")
plt.ylabel("% chance at 1 drops")
plt.ylim(0, 105)
plt.grid(True, linestyle='--', alpha=0.6)

plt.show()
# plt.savefig("phoken_drop_odds.png", dpi=300, bbox_inches="tight")
# plt.show()
