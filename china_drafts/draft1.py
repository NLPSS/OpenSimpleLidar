# def read_arduino_date(bodyData):
#     ser = serial.Serial("COM7", 9600)
#
#     headersArray = ["DataRate=100.000000",
#                     "DataType=Quaternion",
#                     "version=3",
#                     "OpenSimVersion=4.1",
#                     "endheader"]
#
#     bodyArray = ['time']
#
#     modelParts = ['humerus_imu', 'ulna_imu']
#
#     for m_part in modelParts:
#         bodyArray.append(m_part)
#
#     i = 0
#     isRead = False
#
#     while True:
#         arduinoData = ser.readline()
#         pure_data = clear_serial(arduinoData)
#         data_type = get_data_type(pure_data)
#         print(pure_data)
#
#         if data_type == 'start':
#             print("start")
#             curTime = str(datetime.now().strftime('%Y-%m-%d %H-%M-%S'))
#             # curTime = "2023-07-01 10-19-27"
#
#             oSimDiplomaPath = Path(Path.home() / "Documents" / "OpenSim" / "4.2" / "Models" / "diploma" / curTime)
#
#             pattern_files_path = Path(Path.home() / "PycharmProjects" / "arduinoConnection")
#
#             oSimDiplomaPath.mkdir(parents=True)
#
#             resDirName = str(oSimDiplomaPath)
#             os.chdir(resDirName)
#             isRead = True
#             t = 0
#             new_data_arr = []
#             new_data_arr.append(bodyArray)
#             cur_data_row = create_data_row(bodyData)
#
#             ik_file_name = 'motion_' + curTime + ".sto"
#
#             with open(ik_file_name, 'w') as file:
#
#                 for header in headersArray:
#                     file.write(header)
#                     file.write('\n')
#
#                 while isRead:
#                     arduinoData = ser.readline()
#                     pure_data = clear_serial(arduinoData)
#
#                     data_type = get_data_type(pure_data)
#                     print(pure_data + " : " + data_type)
#
#                     if data_type == 'nl':
#                         cur_data_row[cur_data_row.index('time')] = t
#                         new_data_arr.append(cur_data_row)
#                         cur_data_row = create_data_row(bodyData)
#                         t += 0.01
#
#                     elif data_type == 'sensor':
#                         cur_data_row[cur_data_row.index(pure_data)] = 'cur_sensor'
#
#                     elif data_type == 'data' or data_type == 'crashed':
#                         print(pure_data)
#                         cur_data_row[cur_data_row.index('cur_sensor')] = pure_data
#
#                     elif data_type == 'end':
#                         data_table = create_data_table(new_data_arr)
#                         for data_row in data_table:
#                             print(data_row)
#                             file.write(data_row)
#                         file.close()
#                         with open('placement_' + curTime + ".sto", 'w') as file_pl:
#
#                             for header in headersArray:
#                                 file_pl.write(header)
#                                 file_pl.write('\n')
#                             file_pl.write(data_table[0])
#                             file_pl.write(data_table[1])
#                             file_pl.close()
#
#                         isRead = False
#                         pattern_files_dir = str(pattern_files_path)
#                         os.chdir(pattern_files_dir)
#                         ikinematickXML(0, t, curTime, resDirName)
#                         iplacerXML(modelParts[0], "z", 0, 0, 0, curTime, resDirName)