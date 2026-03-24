import serial
from datetime import datetime

def clear_serial(row_data):
    pureData = str(row_data)
    pureData = pureData.replace("b'", "")
    pureData = pureData.replace("\\r\\n'", "")
    return pureData




ser = serial.Serial("COM7", 9600)
curTime = str(datetime.now().strftime('%Y-%m-%d %H-%M-%S'))
arduinoData = ser.readline()


headersArray = ["DataRate=100.000000",
                "DataType=Quaternion",
                "version=3",
                "OpenSimVersion=4.1",
                "endheader"]

bodyArray = ['time', 'humerus_imu', 'ulna_imu', 'hand_imu']

bodyData = {
    "s1": "humerus_imu",
    "s2": "ulna_imu",
    "s3": "hand_imu"
}

i=0
isRead = False

while True:
    arduinoData = ser.readline()
    pure_data = clear_serial(arduinoData)
    print(pure_data)

    if pure_data == 'start':
        curTime = str(datetime.now().strftime('%Y-%m-%d %H-%M-%S'))
        isRead = True
        with open(curTime, 'w') as f:

            for header in headersArray:
                f.write(header)
                f.write('\n')
            t = 0
            title_row = ''
            for i in range(len(bodyArray)):
                if i < len(bodyArray) - 1:
                    title_row = title_row + bodyArray[i] + '\t'
                else:
                    title_row = title_row + bodyArray[i] + '\n'
                f.write(title_row)

            while isRead:
                arduinoData = ser.readline()
                pure_data = clear_serial(arduinoData)
                print(pure_data)
                data = pure_data + '\n'
                finalData = str(t) + '\t' + pure_data
                f.write(finalData)
                t += 0.01
                if pure_data == 'end':

                    f.close()
                    isRead = False











