import math
import matplotlib.pyplot as plt

def activity(initial_activity,half_life,time):
    return initial_activity*math.exp(-0.693*time/half_life)


initial_activity = float(input("What is the initial activity  "))
half_life = float(input("What is the halflife  "))
time = float(input("What is the time "))

result = activity(initial_activity,half_life,time)

print(f"the activity is {result:.2f}")

time = list(range(0, 100, 5))
activities = [activity(initial_activity, half_life, t) for t in time]

plt.plot(time, activities)
plt.xlabel("Time")
plt.ylabel("Activity")
plt.title("Radioactive Decay")
plt.show()

