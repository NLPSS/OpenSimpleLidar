
from datetime import datetime
import xml.etree.ElementTree as ET
from pathlib import Path
import os


def clear_serial(row_data):
    pureData = str(row_data)
    pureData = pureData.replace("b'", "")
    pureData = pureData.replace("\\r\\n'", "")
    return pureData


def get_data_type(clear_data):

    if clear_data.find('imu') != -1:
        return 'sensor'

    elif clear_data == 'start' or clear_data == 'end' or clear_data == 'nl':
        return clear_data

    elif clear_data == "\\n'":
        return 'arduino_noise'

    elif clear_data.find('pot') != -1:
        return 'pot'

    else:
        if clear_data.find('nan') != -1:
            return 'crashed'
        else:
            return 'data'


def create_data_row(bodyData):
    cur_data_row = list(bodyData.keys())
    cur_data_row.insert(0, "time")
    return cur_data_row


def create_data_table(data_array):

    data_table = []
    for data_row in data_array:
        data_table_row = ''
        for i in range(len(data_row)):
            if(i != len(data_row)-1):
                data_table_row = data_table_row + str(data_row[i]) + '\t'
            else:
                data_table_row = data_table_row + str(data_row[i])
        data_table_row = data_table_row + '\n'
        data_table.append(data_table_row)

    return data_table


def ikinematickXML(tStart, tEnd, curDate, oSimDiplomaPath):
    tree = ET.parse('ik_MV_test.xml')
    root = tree.getroot()[0]

    resultDic = {
        "time_range": str(tStart) + " " + str(tEnd),
        "output_motion_file": 'movement_' + curDate + '.sto',
        "orientations_file": 'motion_' + curDate + '.sto'
    }

    fileName = 'ik_setup_' + curDate + '.xml'

    for child in root:

        if child.tag in resultDic.keys():
            child.text = resultDic[child.tag]

    tree.write(oSimDiplomaPath + '\\' + fileName)

    return fileName


def iplacerXML(base_imu_label, base_heading_axis, r_x, r_y, r_z, curDate, oSimDiplomaPath):

    tree = ET.parse('ik_PL_test.xml')
    root = tree.getroot()[0]

    resultDic = {
        "base_imu_label": base_imu_label,
        "base_heading_axis": base_heading_axis,
        "sensor_to_opensim_rotations": str(r_x) + " " + str(r_y) + " " + str(r_z),
        "orientation_file_for_calibration": 'placement_' + curDate + '.sto'
    }


    fileName = 'ik_placement_' + curDate + '.xml'

    for child in root:

        if child.tag in resultDic.keys():
            child.text = resultDic[child.tag]

    tree.write(oSimDiplomaPath + '\\' + fileName)

    return fileName



import serial


ser = serial.Serial("COM10", 9600)



headersArray = ["DataRate=100.000000",
                "DataType=Quaternion",
                "version=3",
                "OpenSimVersion=4.1",
                "endheader"]

bodyArray = ['time']

modelParts = ['humerus_imu', 'ground_imu', 'ulna_imu']

for m_part in modelParts:
    bodyArray.append(m_part)

bodyData = {
    "imu0": "humerus_imu",
    "imu1": "ground_imu",
    "pot0": "ulna_imu"
}

i = 0
isRead = False

while True:
    arduinoData = ser.readline()
    pure_data = clear_serial(arduinoData)
    data_type = get_data_type(pure_data)
    print(pure_data)


    if data_type == 'start':
        print("start")
        curTime = str(datetime.now().strftime('%Y-%m-%d %H-%M-%S'))

        oSimDiplomaPath = Path(Path.home() / "Documents" / "OpenSim" / "4.2" / "Models" / "diploma" / curTime)

        pattern_files_path = Path(Path.home() / "PycharmProjects" / "arduinoConnection")


        oSimDiplomaPath.mkdir(parents=True)

        resDirName = str(oSimDiplomaPath)
        os.chdir(resDirName)
        isRead = True
        t = 0
        new_data_arr = [bodyArray]
        cur_data_row = create_data_row(bodyData)

        ik_file_name = 'motion_' + curTime + ".sto"

        with open(ik_file_name, 'w') as file:

            for header in headersArray:
                file.write(header)
                file.write('\n')

            while isRead:
                arduinoData = ser.readline()
                pure_data = clear_serial(arduinoData)

                data_type = get_data_type(pure_data)
                print(pure_data + " : " + data_type)

                if data_type == 'nl':
                    cur_data_row[cur_data_row.index('time')] = t
                    new_data_arr.append(cur_data_row)
                    cur_data_row = create_data_row(bodyData)
                    t += 0.5

                elif data_type == 'sensor':
                    cur_data_row[cur_data_row.index(pure_data)] = 'cur_sensor'

                elif data_type == 'data' or data_type == 'crashed':
                    print(pure_data)
                    cur_data_row[cur_data_row.index('cur_sensor')] = pure_data

                elif data_type == 'end':
                    data_table = create_data_table(new_data_arr)
                    for data_row in data_table:
                        print(data_row)
                        file.write(data_row)
                    file.close()
                    with open('placement_' + curTime + ".sto", 'w') as file_pl:

                        for header in headersArray:
                            file_pl.write(header)
                            file_pl.write('\n')
                        file_pl.write(data_table[0])
                        file_pl.write(data_table[1])
                        file_pl.close()

                    isRead = False
                    pattern_files_dir = str(pattern_files_path)
                    os.chdir(pattern_files_dir)
                    ikinematickXML(0, t, curTime, resDirName)
                    iplacerXML('ground_imu', "z", 0, 0, 0, curTime, resDirName)

