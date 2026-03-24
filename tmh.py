import serial
import datetime
from pathlib import Path

ser = serial.Serial("COM10", 115200)
curTime = str(datetime.now().strftime('%Y-%m-%d %H-%M-%S'))
oSimDiplomaPath = Path(Path.home() / "Documents" / "OpenSim" / "4.5" / "Models" / "tmh" / curTime)
pattern_files_path = Path(Path.home() / "Documents" / "OpenSim_project")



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


headersArray = ["DataRate=100.000000",
                "DataType=Quaternion",
                "version=3",
                "OpenSimVersion=4.1",
                "endheader"]

bodyArray = ['time']

modelParts = ['humerus_imu', 'ground_imu', 'ulna_imu']

for m_part in modelParts:
    bodyArray.append(m_part)


t = 0


ard_mes = "1,0,0,0;0,0,0,1;0,1,0,0"

q_mass = ard_mes.split(';')

new_data_arr = [bodyArray]


#  Чтение данных
for _ in range(200):
    
    
    time += 0.5


#  После окончания чтения данных