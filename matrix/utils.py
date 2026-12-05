from matrix import consts, initialise
from rgbmatrix import graphics, RGBMatrix, RGBMatrixOptions
import time

from PIL import Image
import string # Added By CBA
from datetime import datetime # Added by CBA

# Clears matrix
def clearScreen():
    initialise.rgbMatrix.Clear()

def setBrightness(brightness):
    brightness = max(0, min(initialise.MAX_BRIGHTNESS, int(brightness)))
    initialise.save_brightness(brightness)
    initialise.rgbMatrix.SetBrightness(brightness)
    initialise.current_brightness = brightness
    return brightness

# Displays given text to the matrix
def dispText(text, posx, posy, colour, font=consts.smallFont):
    initialise.canvas.Clear()
    graphics.DrawText(initialise.canvas, font, posx, posy, colour, text)
    initialise.canvas = initialise.rgbMatrix.SwapOnVSync(initialise.canvas)

def displayCurrentTime():
    current_text = datetime.now().astimezone().strftime("%H:%M:%S")
    dispText(current_text, 64 - len(current_text) * 5, 38, consts.GREEN, font=consts.largeFont)
    time.sleep(0.25)

def displayPomodoro(end_timestamp, break_minutes):
    remaining = max(0, int(end_timestamp - time.time() + 0.999))
    timer_text = formatTimer(remaining)
    break_text = f"Break:{break_minutes:02}m"
    estimated_text = f"EST:{datetime.fromtimestamp(end_timestamp).strftime('%H:%M')}"
    drawTimer(timer_text, remaining == 0, break_text, estimated_text)
    time.sleep(0.25)

def displayCountdown(end_timestamp):
    remaining = max(0, int(end_timestamp - time.time() + 0.999))
    drawTimer(formatTimer(remaining), remaining == 0)
    time.sleep(0.25)

def displayStopwatch(start_timestamp, elapsed_seconds=0):
    elapsed = max(0, int(time.time() - start_timestamp + elapsed_seconds))
    drawTimer(formatTimer(elapsed))
    time.sleep(0.25)

def displayStopwatchElapsed(elapsed_seconds):
    drawTimer(formatTimer(elapsed_seconds))
    time.sleep(0.25)

def formatTimer(seconds):
    hours, remainder = divmod(max(0, int(seconds)), 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}"

def drawTimer(timer_text, strobe=False, left_text=None, right_text=None):
    initialise.canvas.Clear()

    if not strobe or int(time.monotonic() * 2) % 2 == 0:
        graphics.DrawText(initialise.canvas, consts.largeFont, 24, 38, consts.GREEN, timer_text)

    if left_text is not None:
        graphics.DrawText(initialise.canvas, consts.smallFont, 0, 61, consts.WHITE, left_text)
    if right_text is not None:
        graphics.DrawText(
            initialise.canvas,
            consts.smallFont,
            128 - len(right_text) * 6,
            61,
            consts.WHITE,
            right_text,
        )

    initialise.canvas = initialise.rgbMatrix.SwapOnVSync(initialise.canvas)

def dispLogo():
    image = Image.open('logo.png')
    image.thumbnail((50, 50), Image.ANTIALIAS)
    initialise.rgbMatrix.SetImage(image.convert('RGB'),37,5) # rgbMatrix is not global its only created inside initialise.py 
# Code By CBA
def revtext(text): # Reveal Text
	temp = ''
	for ch in text:
		for i in string.printable:
			if i == ch or ch == '':
				time.sleep(0.009)
				new_text = temp+i
				dispText(new_text,5,20,consts.GREEN)
				temp = temp + ch
				break
			else:
				time.sleep(0.009)
				new_text = temp + i
				dispText(new_text,5,20,consts.GREEN)
			time.sleep(0.03)
			
	time.sleep(1)
# End of Code By CBA

# if __name__ == "__main__":
#     # Flags
#     parser = argparse.ArgumentParser()
#     parser.add_argument('-t', '--text', required=True)
#     parser.add_argument('-x', '--posX', required=True)
#     parser.add_argument('-y', '--posY', required=True)

#     args = parser.parse_args()

#     try:
#         while True:
#             dispText(args.text, int(args.posX), int(args.posY), consts.RED)
#             consts.james = 99999

#     except KeyboardInterrupt:
#         initialise.rgbMatrix.Clear()
