import time
# import board
# import adafruit_icm20x
from icm20948 import ICM20948

imu = ICM20948()

while True:
    x, y, z = imu.read_magnetometer_data()
    ax, ay, az, gx, gy, gz = imu.read_accelerometer_gyro_data()
    print("""
Accel (g):  {:05.2f} {:05.2f} {:05.2f}
Gyro (dps): {:05.2f} {:05.2f} {:05.2f}
Mag (uT):   {:05.2f} {:05.2f} {:05.2f}""".format(
        ax, ay, az, gx, gy, gz, x, y, z
        ))

    time.sleep(1)
