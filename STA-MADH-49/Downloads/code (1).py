ph_sensor_1 = None
TDS_sensor = None
tankHeight = None
waterLevel = None
distance = None


import RPi.GPIO as GPIO
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
from grok_i2c_peripherals import init_i2c_bus
from grok_i2c_peripherals import read_adc
from grok_i2c_peripherals import write_analog
init_i2c_bus()

from grok_i2c_peripherals import init_i2c_bus
from grok_i2c_peripherals import read_adc
from grok_i2c_peripherals import write_analog
init_i2c_bus()
import time
GPIO.setup((10), GPIO.IN)
GPIO.setup((9), GPIO.OUT)

def phValue(analog_channel):
	Value = read_adc(analog_channel)
	if Value != 0:
		Voltage = Value *6/1024
		ph = ((3.91007-Voltage)/0.18)
		return ph

def tdsValue(analog_channel):
	Value = read_adc(analog_channel)
	if Value != 0:
		Voltage = Value *5/1024
		tds = int((133.42/Voltage*Voltage*Voltage - 255.86*Voltage*Voltage + 857.39*Voltage)*0.5)
		return tds
def calculate_distance(echo_pin,trigger_pin):
	GPIO.output(trigger_pin, True)
	time.sleep(0.00001)
	GPIO.output(trigger_pin, False)

	while GPIO.input(echo_pin) == 0:
		start = time.time()
	while GPIO.input(echo_pin) == 1:
		stop = time.time()
	measuredTime = stop - start
	distanceBothWays = measuredTime * 33112
	distance = distanceBothWays / 2
	print("Distance : {0:5.1f}cm".format(distance))
	return distance
while True:
  ph_sensor_1 = phValue(1)

  print('PH Value Is:' + str(ph_sensor_1))
  TDS_sensor = tdsValue(2)

  print('TDS Value Is:' + str(TDS_sensor))
  time.sleep(5)
  tankHeight = 25
  waterLevel = 20
  distance = calculate_distance((10),(9))
  if waterLevel > (20):
    GPIO.output(17, True)
def calculate_distance(echo_pin,trigger_pin):
	GPIO.output(trigger_pin, True)
	time.sleep(0.00001)
	GPIO.output(trigger_pin, False)

	while GPIO.input(echo_pin) == 0:
		start = time.time()
	while GPIO.input(echo_pin) == 1:
		stop = time.time()
	measuredTime = stop - start
	distanceBothWays = measuredTime * 33112
	distance = distanceBothWays / 2
	print("Distance : {0:5.1f}cm".format(distance))
	return distance

