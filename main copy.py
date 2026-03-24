import serial

ser = serial.Serial("COM7", 9600)

headersArray = ["DataRate=100.000000",
                "DataType=Quaternion",
                "version=3",
                "OpenSimVersion=4.1",
                "endheader"]

bodyArray = ['time', 'humerus_imu', 'ulna_imu', 'ground_imu']

bodyData = {
    "imu1": "humerus_imu",
    "imu2": "ulna_imu",
    "imu3": "hand_imu"
}
arduinoData = ser.readline()

with open('readme.txt', 'w') as f:

    for header in headersArray:
        f.write(header)
        f.write('\n')

    i = 0
    t = 0

    title_row = ''
    for i in range(len(bodyArray)):
        if i < len(bodyArray)-1:
            title_row = title_row + bodyArray[i] + '\t'
        else:
            title_row = title_row + bodyArray[i] + '\n'
    f.write(title_row)

    while i<200:
        x = ser.readline()
        pureData = str(x)
        pureData = pureData.replace("b'", "")
        pureData = pureData.replace("\\r\\n'", "")
        pureData = pureData + '\n'
        finalData = str(t) + '\t' + pureData
        f.write(finalData)
        i += 1
        t += 0.01

    f.close()

