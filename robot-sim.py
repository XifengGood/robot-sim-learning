import time
import random

robot_name = 'robot_1'
print(robot_name)

battery_level = 100.0
position = 0
is_running = True
obstacle_pos = 20


def move_forward(current_pos, speed):
    noise = random.uniform(-0.1,0.1)
    real_distance = speed + noise
    new_pos = current_pos + real_distance
    return new_pos

def main():
    global is_running,battery_level,position,obstacle_pos

    while is_running:
        if abs(obstacle_pos-position)<1:
            print("Error! Crashed!")
            break
        if battery_level < 20:
            print("Warning: Low Battery!")
            is_running = False
            break
        position = move_forward(position,1.5)
        battery_level -= 5.0
        print(f"Status: Moving | Pos: {position:.2f}m | Battery: {battery_level}%")
        time.sleep(0.5)
    print("System Shutdown.")

main()