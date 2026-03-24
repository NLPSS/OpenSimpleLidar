
from datetime import datetime
import xml.etree.ElementTree as ET
from pathlib import Path
import os
import math as m

import numpy as np
import quaternion

import math as m

def q_rot(q, degX=0, degY=0, degZ=0):
    radX = m.radians(degX) / 2
    radY = m.radians(degY) / 2
    radZ = m.radians(degZ) / 2
    q[0] = m.cos(radX) * m.cos(radY) * m.cos(radZ) + m.sin(radX) * m.sin(radY) * m.sin(radZ)
    q[1] = m.sin(radX) * m.cos(radY) * m.cos(radZ) - m.cos(radX) * m.sin(radY) * m.sin(radZ)
    q[2] = m.cos(radX) * m.sin(radY) * m.cos(radZ) + m.sin(radX) * m.cos(radY) * m.sin(radZ)
    q[3] = m.cos(radX) * m.cos(radY) * m.sin(radZ) + m.sin(radX) * m.sin(radY) * m.cos(radZ)
    q_str = f'{q[0]}, {q[1]}, {q[2]}, {q[3]}'
    return q_str


def arrrRadToDeg(arr):
    deg_arr = []
    for i in range(len(arr)):
        deg_arr.append(np.rad2deg(arr[i]))
    return deg_arr


def q_to_string(q):
    q_arr = quaternion.as_float_array(q)
    q_str = f'{q_arr[0]}, {q_arr[1]}, {q_arr[2]}, {q_arr[3]}'
    return q_str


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
        "output_motion_file": 'test_wrist_movement_' + curDate + '.sto',
        "orientations_file": 'test_wrist_motion_' + curDate + '.sto'
    }

    fileName = 'test_wrist_ik_setup_' + curDate + '.xml'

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
        "orientation_file_for_calibration": 'test_wrist_placement_' + curDate + '.sto'
    }   


    fileName = 'test_wrist_ik_placement_' + curDate + '.xml'

    for child in root:

        if child.tag in resultDic.keys():
            child.text = resultDic[child.tag]

    tree.write(oSimDiplomaPath + '\\' + fileName)

    return fileName


headersArray = ["DataRate=100.000000",
                "DataType=Quaternion",
                "version=3",
                "OpenSimVersion=4.1",
                "endheader"]

bodyArray = ['time']

modelParts = ['ground_imu', 'radius_imu']

for m_part in modelParts:
    bodyArray.append(m_part)


curTime = 'test_wrist_' + str(datetime.now().strftime('%Y-%m-%d %H-%M-%S'))
oSimDiplomaPath = Path(Path.home() / "Documents" / "OpenSim" / "4.5" / "Models" / "tmh" / "test_wrist" / curTime)
print(Path.home())
pattern_files_path = Path(Path.home() / "YandexDisk" / "МИИТ" / "Кандидатская" / "Код" / "VIRT_IMU" )
oSimDiplomaPath.mkdir(parents=True)

resDirName = str(oSimDiplomaPath)
os.chdir(resDirName)
new_data_arr = [bodyArray]

ik_file_name = 'test_wrist_motion_' + curTime + ".sto"
t = 10


for i in range(0, t*90):
    time_stamp = i/10
    deg = i
    # print(deg)
    new_data_row = []
    # q1 = '0,1,0,0'
    # q1_m = np.quaternion(0, 1, 0, 0)
    q1 = '1,0,0,0'
    q2 = q_rot([0, 1, 0, 0], degZ=deg)
    q3 = '1,0,0,0'
    new_data_row.append(deg)
    new_data_row.append(q1)
    new_data_row.append(q2)
    # new_data_row.append(q3)
    new_data_arr.append(new_data_row)


with open(ik_file_name, 'w') as file:

    for header in headersArray:
        file.write(header)
        file.write('\n')

    data_table = create_data_table(new_data_arr)
    for data_row in data_table:
        # print(data_row)
        file.write(data_row)
    file.close()


    with open('test_wrist_placement_' + curTime + ".sto", 'w') as file_pl:

        for header in headersArray:
            file_pl.write(header)
            file_pl.write('\n')
        file_pl.write(data_table[0])
        file_pl.write(data_table[1])
        file_pl.close()

        pattern_files_dir = str(pattern_files_path)
        os.chdir(pattern_files_dir)
        ikinematickXML(10, t*3, curTime, resDirName)
        iplacerXML('ground_imu', "y", 0, 0, 0, curTime, resDirName)
