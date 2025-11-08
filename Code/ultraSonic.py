import RPi.GPIO as GPIO
import time

# Set GPIO mode to BCM
GPIO.setmode(GPIO.BCM)

# Set the GPIO pins
led_pin = 23  # LED pin
trigger_pin = 20  # HC-SR04 trigger p
echo_pin = 21  # HC-SR04 echo pin
buzzer_pin = 24  # Buzzer pin
relay_pin = 18  # Relay pin (connected to GPIO 18, pin 12 on the Pi)

# Setup pins
GPIO.setup(led_pin, GPIO.OUT)            # LED output pin
GPIO.setup(trigger_pin, GPIO.OUT)        # Trigger pin of ultrasonic sensor
GPIO.setup(echo_pin, GPIO.IN)            # Echo pin of ultrasonic sensor
GPIO.setup(buzzer_pin, GPIO.OUT)         # Buzzer output pin
GPIO.setup(relay_pin, GPIO.OUT, initial=GPIO.HIGH)  # Initialize relay as HIGH (motor OFF initially)

# Function to measure distance
def measure_distance():
    # Send a trigger pulse
    GPIO.output(trigger_pin, True)
    time.sleep(0.00001)
    GPIO.output(trigger_pin, False)

    start_time = time.time()
    stop_time = time.time()

    # Save StartTime
    while GPIO.input(echo_pin) == 0:
        start_time = time.time()

    # Save time of arrival
    while GPIO.input(echo_pin) == 1:
        stop_time = time.time()

    # Time difference between start and arrival
    time_elapsed = stop_time - start_time
    # Multiply with the sonic speed (34300 cm/s) and divide by 2 (there and back)
    distance = (time_elapsed * 32300) / 2

    return distance

# Main loop
try:
    while True:
        #distance = measure_distance()  # Measure the distance
        #print("Distance:", distance, "cm")

        # Define the threshold distance (in cm)
        threshold_distance = 10

        # Check if the object is within the threshold distance
        #if distance < threshold_distance:
            #GPIO.output(led_pin, GPIO.HIGH)   # Turn ON LED
            #GPIO.output(buzzer_pin, GPIO.HIGH)  # Turn ON Buzzer
            #GPIO.output(relay_pin, GPIO.LOW)  # Make GPIO 18 LOW (turn ON motor via relay)
            #print("LED ON, Buzzer ON, Motor OFF")
        #else:
            #GPIO.output(led_pin, GPIO.LOW)   # Turn OFF LED
            #GPIO.output(buzzer_pin, GPIO.LOW)  # Turn OFF Buzzer
            #GPIO.output(relay_pin, GPIO.HIGH)  # Make GPIO 18 HIGH (turn OFF motor via relay)
            #print("LED OFF, Buzzer OFF, Motor ON")
        
        GPIO.output(relay_pin, GPIO.LOW)
        # Short delay to prevent excessive CPU usage
        time.sleep(0.01)

# Cleanup the GPIO pins on program termination
except KeyboardInterrupt:
    print("Program terminated by User")
finally:
    GPIO.cleanup()



