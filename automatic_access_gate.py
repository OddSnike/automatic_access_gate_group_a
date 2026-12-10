try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:
    PIR_PIN = 11
    SERVO_PIN = 12
    BUTTON_PIN = 13

    servo_motor = None

    gate_open = False
    gate_angle = 0.0

    GPIO.setmode(GPIO.BOARD)

    def __init__(self):

        GPIO.setup(self.PIR_PIN,GPIO.IN)
        GPIO.setup(self.SERVO_PIN, GPIO.OUT)
        GPIO.setup(self.BUTTON_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

        self.servo_motor = GPIO.PWM(self.SERVO_PIN, 50)
        self.servo_motor.start(5)


    def is_person_detected(self) -> bool:
        val = GPIO.input(self.PIR_PIN)

        if val not in [GPIO.HIGH, GPIO.LOW]:
            raise AutomaticAccessGateError

        if val:
            return True
        return False

    def set_gate_angle(self, angle: float) -> None:

        if not (0 <= angle <= 180):
            raise AutomaticAccessGateError

        duty = 5 + (angle / 180.0) * 5
        self.servo_motor.ChangeDutyCycle(duty)
        self.gate_angle = angle
        if angle > 0:
            self.gate_open = True
        else:
            self.gate_open = False

    def update_gate(self) -> None:
        if self.is_person_detected():
            self.set_gate_angle(90)
        else:
            self.set_gate_angle(0)

    def close_gate_override(self) -> None:
        if GPIO.input(self.BUTTON_PIN) == GPIO.HIGH:
            self.gate_angle = 0
            self.gate_open = False
            self.servo_motor.ChangeDutyCycle(5)
            print("IT WORKS")

    def cleanup(self) -> None:
        self.servo_motor.stop()
        GPIO.cleanup(self.PIR_PIN)
        GPIO.cleanup(self.SERVO_PIN)
        GPIO.cleanup(self.BUTTON_PIN)
