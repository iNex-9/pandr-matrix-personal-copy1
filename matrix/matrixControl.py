from matrix import utils, consts
import sys

import threading

def checkInput():
	global mode
	while True:
        	mode = input()

inputChecker = threading.Thread(target=checkInput, daemon=True)

inputChecker.start()

mode = ""
last_brightness_command = None

try:
	while True:
		if not mode.startswith('brightness '):
			last_brightness_command = None

		if mode == 'clock':
			utils.displayCurrentTime()
		elif mode.startswith('pomodoro '):
			_, end_timestamp, break_minutes = mode.split()
			utils.displayPomodoro(float(end_timestamp), int(break_minutes))
		elif mode.startswith('countdown '):
			_, end_timestamp = mode.split()
			utils.displayCountdown(float(end_timestamp))
		elif mode.startswith('stopwatchpaused '):
			_, elapsed_seconds = mode.split()
			utils.displayStopwatchElapsed(float(elapsed_seconds))
		elif mode.startswith('stopwatch '):
			_, start_timestamp, elapsed_seconds = mode.split()
			utils.displayStopwatch(float(start_timestamp), float(elapsed_seconds))
		elif mode.startswith('brightness '):
			if mode != last_brightness_command:
				_, brightness = mode.split()
				utils.setBrightness(int(brightness))
				last_brightness_command = mode
			utils.displayCurrentTime()
		elif mode == 'screensaver':
			utils.screenSaver()
		elif mode == 'weather':
			utils.displayWeather()
		elif 'disptext' in mode:
			localText = mode.removeprefix('disptext ')
			 # if localText.startswith()
			utils.dispText(localText, 5, 20, consts.GREEN, font=consts.largeFont)
		elif mode == 'logo':
			utils.dispLogo()
		elif 'revtext' in mode: #Added By CBA
			localText = mode.removeprefix('revtext ')
			utils.revtext(localText)
		else:
			utils.clearScreen()

except KeyboardInterrupt:
	utils.clearScreen()
	sys.exit()
