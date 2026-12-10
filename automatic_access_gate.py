try:
    import RPi.GPIO as GPIO
except (ImportError, RuntimeError):
    from mock import GPIO
from automatic_access_gate_error import AutomaticAccessGateError


class AutomaticAccessGate:
    PIR_PIN = 11
    GPIO.setmode(GPIO.BOARD)

    def __init__(self):

        GPIO.setup(self.PIR_PIN,GPIO.IN)

    def is_person_detected(self) -> bool:
        val = GPIO.input(self.PIR_PIN)

        if val not in [GPIO.HIGH, GPIO.LOW]:
            raise AutomaticAccessGateError

        if val:
            return True
        return False

    def set_gate_angle(self, angle: float) -> None:
        pass

    def update_gate(self) -> None:
        pass

    def close_gate_override(self) -> None:
        pass

    def cleanup(self) -> None:
        GPIO.cleanup(self.PIR_PIN)
