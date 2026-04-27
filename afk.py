import pyautogui
import time
import keyboard
import threading
import tkinter as tk

# Define detection region (x, y, width, height)
REGION = (926, 80, 1313, 697)  # adjust to your Roblox area

def find_and_click_green():
    # Screenshot screen or region
    if REGION:
        screenshot = pyautogui.screenshot(region=REGION)
        offset_x, offset_y = REGION[0], REGION[1]
    else:
        screenshot = pyautogui.screenshot()
        offset_x, offset_y = 0, 0

    width, height = screenshot.size
    for x in range(0, width, 5):  # step for speed
        for y in range(0, height, 5):
            r, g, b = screenshot.getpixel((x, y))
            if g > 180 and r < 100 and b < 100:  # detect green
                pyautogui.moveTo(offset_x + x, offset_y + y, duration=0.1)
                pyautogui.click()
                return True
    return False

def bot_loop(start_time, label):
    m_active = False
    m_start_time = 0

    while True:
        elapsed = int(time.time() - start_time)
        h, m, s = elapsed // 3600, (elapsed % 3600) // 60, elapsed % 60

        # Update timer label
        label.config(text=f"AFK Time: {h:02d}:{m:02d}:{s:02d}")

        # Look for green
        if not m_active and find_and_click_green():
            keyboard.press_and_release("m")
            print("\n[INFO] Found green and pressed M!")
            m_active = True
            m_start_time = time.time()

        # If M was pressed, check if 85s passed
        if m_active and time.time() - m_start_time >= 85:
            keyboard.press_and_release("m")
            print("[INFO] Pressed M again after 85.")
            m_active = False

        time.sleep(0.5)

def show_region_outline(region):
    # Transparent topmost window
    outline = tk.Tk()
    outline.overrideredirect(True)
    outline.attributes("-topmost", True)
    outline.attributes("-transparentcolor", "white")
    outline.geometry(f"{region[2]}x{region[3]}+{region[0]}+{region[1]}")

    canvas = tk.Canvas(outline, width=region[2], height=region[3], bg="white", highlightthickness=0)
    canvas.pack()

    # Draw red rectangle outline
    canvas.create_rectangle(0, 0, region[2], region[3], outline="black", width=3)

    # Keep the outline visible
    outline.update()
    return outline

def start_bot():
    start_time = time.time()

    # GUI setup
    root = tk.Tk()
    root.title("AFK Timer")
    root.attributes("-topmost", True)  # always on top
    root.geometry("200x60+50+50")      # small window
    root.resizable(False, False)

    label = tk.Label(root, text="AFK Time: 00:00:00", font=("Arial", 14))
    label.pack(expand=True)

    # Show the detection region outline
    outline_window = show_region_outline(REGION)

    # Run bot loop in a thread so GUI stays responsive
    thread = threading.Thread(target=bot_loop, args=(start_time, label), daemon=True)
    thread.start()

    root.mainloop()

if __name__ == "__main__":
    print("Starting AFK bot... Close the AFK Timer window to stop.")
    time.sleep(2)
    start_bot()