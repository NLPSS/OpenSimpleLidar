import xml.etree.ElementTree as ET

from datetime import datetime
from pathlib import Path




curTime = str(datetime.now().strftime('%Y-%m-%d %H-%M-%S'))
oSimDiplomaPath = Path(Path.home() / "Documents" / "OpenSim" / "4.2" / "Models" / "diploma" / curTime)
oSimDiplomaPath.mkdir(parents=True)
resDirName = str(oSimDiplomaPath)


def ikinematickXML(tStart, tEnd, curDate, oSimDiplomaPath):
    tree = ET.parse('ik_MV_test.xml')
    root = tree.getroot()[0]

    resultDic = {
        "time_range": str(tStart) + " " + str(tEnd),
        "output_motion_file": 'motion_' + curDate + '.sto',
        "orientations_file": 'orientation_' + curDate + '.sto'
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



# ikinematickXML(0, 1.7, curTime, resDirName)

iplacerXML("test_imu", "z", 0, 0, 3.14, curTime, resDirName)