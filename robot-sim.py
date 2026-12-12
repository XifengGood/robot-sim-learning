import time
import random
import sys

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


def battery_bar(level, width=20):
    filled = max(0, min(width, round(level / 100 * width)))
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def draw_visualization(position, battery, status):
    track_width = 50
    end_position = obstacle_pos + 5

    track_chars = list("." * track_width)
    for index in range(track_width):
        world_pos = index * end_position / (track_width - 1)
        if abs(world_pos - obstacle_pos) < 0.35:
            track_chars[index] = "|"

    robot_index = round(position / end_position * (track_width - 1))
    robot_index = max(0, min(track_width - 1, robot_index))
    track_chars[robot_index] = "R"

    if sys.stdout.isatty():
        sys.stdout.write("\033[H\033[2J")

    print("  {}  Robot Simulation".format(robot_name))
    print("  " + "".join(track_chars))
    print("  0m" + " " * (track_width - 5) + "{}m".format(end_position))
    print("  R: Robot  |: Obstacle  Position: {:.2f}m".format(position))
    print("  Battery: {} {:.1f}%".format(battery_bar(battery), battery))
    print("  Status: {}".format(status))
    sys.stdout.flush()


def draw_position_history(history):
    if len(history) < 2:
        return

    print("\nPosition history:")
    max_value = max(obstacle_pos, max(history))
    rows = 8
    for row in range(rows, -1, -1):
        threshold = max_value * row / rows
        line = "".join(
            "*" if value >= threshold else " "
            for value in history
        )
        print("{:5.1f}m |{}".format(threshold, line))
    print("       +" + "-" * len(history))


def main():
    global is_running,battery_level,position,obstacle_pos

    position_history = []
    draw_visualization(position, battery_level, "Starting")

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
        position_history.append(position)
        draw_visualization(position, battery_level, "Moving")
        time.sleep(0.5)

    draw_position_history(position_history)
    print("System Shutdown.")


if __name__ == "__main__":
    main()