# Virtual Mouse using Computer Vision 

Control your mouse cursor — move, click, and scroll — using just your hand gestures in front of a webcam. No physical mouse needed.

## 🎥 Demo

<!--
  Upload your 30-second video here:
  1. Open this file in GitHub's web editor (click the pencil/edit icon on README.md in your repo).
  2. Drag and drop your video file directly into the text box where you want it to appear.
  3. GitHub will auto-generate a link/embed for it — commit the change.
  Once done, delete this comment block.
-->
https://github.com/user-attachments/assets/0e621a41-24e7-4e25-95e4-c83a608d66b7


## 🚀 Features

- **Cursor Movement** — Move your index finger to control the mouse pointer on screen.
- **Click** — Pinch your thumb and index finger together to perform a left click.
- **Scroll** — Bring your index and middle finger close together, then move your hand up/down to scroll.
- **Live Hand Tracking Overlay** — Visual feedback with tracked landmarks shown on the webcam feed.

## 🛠️ Tech Stack

- **Python**
- **OpenCV** — for video capture and frame processing
- **MediaPipe** — for real-time hand landmark detection
- **PyAutoGUI** — for controlling the OS-level mouse cursor

## ⚙️ How It Works

1. The webcam feed is captured frame-by-frame using OpenCV.
2. MediaPipe's Hands solution detects 21 hand landmarks in real time.
3. Key landmarks (index fingertip, thumb tip, middle fingertip, wrist) are tracked and mapped from camera resolution to screen resolution.
4. Distances between these landmarks determine the action:
   - Small distance between **thumb** and **index finger** → Click
   - Small distance between **index** and **middle finger**, combined with vertical hand orientation → Scroll up/down
   - Otherwise → Move cursor to index finger position

## 📦 Installation
Follow the steps given below:

```bash
git clone https://github.com/shubhimishra1606/AI_Virtual_Mouse.git
cd AI_Virtual_Mouse
pip install -r requirements.txt
```


## ▶️ Usage

Run the command given below in the terminal:

```bash
python virtual_mouse.py
```

- Show your hand to the webcam.
- Move your index finger to move the cursor.
- Pinch thumb + index finger to click.
- Pinch index + middle finger and move hand up/down to scroll.
- Press **`q`** to quit.



## 👩‍💻 Author

Made by Shubhi Mishra — feel free to connect or reach out with feedback!

