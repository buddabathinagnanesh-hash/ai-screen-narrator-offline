import time
import threading
import keyboard
import pyttsx3
import pytesseract
import cv2
import numpy as np
from PIL import ImageGrab

from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

# =========================
# TEXT TO SPEECH
# =========================
engine = pyttsx3.init()
engine.setProperty("rate", 165)

# =========================
# LOAD OFFLINE VISION MODEL (ONCE)
# =========================
print("🔄 Loading offline vision model... (one-time)")

processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)
model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model.eval()

print("✅ Model loaded and idle\n")

# =========================
# IMAGE CAPTION
# =========================
def caption_image(image):
    inputs = processor(image, return_tensors="pt")
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=30)
    return processor.decode(out[0], skip_special_tokens=True)

# =========================
# OCR TEXT EXTRACTION
# =========================
def extract_text(image):
    gray = cv2.cvtColor(np.array(image), cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    return text.strip()

# =========================
# SMART SUMMARY (RULE-BASED)
# =========================
def summarize(caption, ocr_text):
    caption = caption.lower()
    ocr_text = ocr_text.lower()

    if any(x in ocr_text for x in ["chat", "search", "new tab", "browser"]):
        return "A web browser window is open, possibly showing a chat or search page."

    if any(x in ocr_text for x in ["def ", "import ", "{", "};"]):
        return "A code editor window is open with programming content."

    if "settings" in caption or "settings" in ocr_text:
        return "The system settings window appears to be open."

    if len(ocr_text) == 0:
        return "A window is open, but I cannot clearly read any visible text."

    return "A desktop window is open with text content visible."

# =========================
# SCREEN ANALYSIS (HOTKEY)
# =========================
busy = False

def analyze_screen():
    global busy
    if busy:
        return

    busy = True
    print("\n⚡ Hotkey pressed")
    print("📸 Capturing screen...")

    image = ImageGrab.grab()

    print("🧠 Analyzing image...")
    caption = caption_image(image)

    print("🔍 Reading visible text...")
    text = extract_text(image)

    summary = summarize(caption, text)

    final_output = f"I may be mistaken. {summary}"

    print("🗣️ Speaking:")
    print(final_output)

    engine.say(final_output)
    engine.runAndWait()

    busy = False

# =========================
# HOTKEY LISTENER
# =========================
keyboard.add_hotkey("ctrl+shift+q", lambda: threading.Thread(target=analyze_screen).start())

print("✅ Offline Screen Voice Agent READY")
print("👉 Press Ctrl + Shift + Q to analyze screen")
print("👉 Press Ctrl + C to exit\n")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n👋 Exiting...")
