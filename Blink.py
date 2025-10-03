import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7,GPIO.OUT)

for i in range(21):
GPIO.output(7,True)
print("ON")
time.sleep(1)

GPIO.output(7,False)
print("off")
time.sleep(1)

print("program stopped")
GPIO.cleanup()

