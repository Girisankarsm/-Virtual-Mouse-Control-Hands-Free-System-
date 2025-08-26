# -Virtual-Mouse-Control-Hands-Free-System-
A Python-based AI Virtual Mouse that uses MediaPipe and OpenCV for real-time hand tracking and PyAutoGUI for system control. This project allows you to control your computer without touching a physical mouse, using only your hand gestures.

✨ Features

🖐 Hand Tracking (via MediaPipe) – detects hand landmarks in real time.

🎯 Mouse Movement – control cursor with your index finger tip.

👆 Left Click – pinch index finger + thumb.

👉 Right Click – pinch middle finger + thumb.

✊ Exit Gesture – make a fist to close the application.

💻 Cross-platform – works on macOS, Windows, and Linux.

🛠️ Tech Stack

Python 3.12+

OpenCV
 – for video capture and image processing

MediaPipe
 – for hand landmark detection

PyAutoGUI
 – for controlling mouse events

🚀 Installation

Clone the repo:

git clone https://github.com/your-username/virtual-mouse-control.git
cd virtual-mouse-control


Create and activate a virtual environment:

python3 -m venv mp-env
source mp-env/bin/activate   # On macOS/Linux
mp-env\Scripts\activate      # On Windows


Install dependencies:

pip install -r requirements.txt

▶️ Usage

Run the script:

python virtual_mouse.py


Gestures:

Index finger → Move mouse

Index + Thumb pinch → Left Click

Middle + Thumb pinch → Right Click

Fist → Exit application

📸 Demo

(Add a GIF or screenshot of your project in action here)

📌 Future Improvements

🖱️ Scrolling with hand gestures

🎙️ Voice commands integration

🧠 Custom gesture training with ML

🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to fork this repo and submit a PR.

📜 License

This project is licensed under the MIT License.
