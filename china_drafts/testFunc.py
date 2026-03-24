bodyArray = ['time']

modelParts = ['humerus_imu', 'ulna_imu']

for m_part in modelParts:
    bodyArray.append(m_part)

bodyData = {
    "imu1": "humerus_imu",
    "imu2": "ulna_imu",
}

def get_data_type(clear_data):

    if clear_data.find('imu') != -1:
        return 'sensor'

    elif clear_data == 'start' or clear_data == 'end' or clear_data == 'nl':
        return clear_data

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

testArr = ['start',
                'imu1', '0.15,-0.99,0.03,0.01', 'imu2', 'nan,nan,nan,nan',
            'nl', 'imu1', '0.15,-0.99,0.03,0.01', 'imu2', 'nan,nan,nan,nan',
            'nl', 'imu1', '0.15,-0.99,0.03,0.01', 'imu2', 'nan,nan,nan,nan',
            'nl', 'imu1', '0.15,-0.99,0.03,0.01', 'imu2', 'nan,nan,nan,nan',
            'nl', 'imu1', '0.15,-0.99,0.03,0.01', 'imu2', 'nan,nan,nan,nan',
            'nl', 'imu1', '0.15,-0.99,0.03,0.01', 'imu2', 'nan,nan,nan,nan',
            'nl', 'end']

for elem in testArr:
    mes_type = get_data_type(elem)

    if mes_type == 'start':
        t = 0
        new_data_arr = []
        new_data_arr.append(bodyArray)
        cur_data_row = create_data_row(bodyData)

    elif mes_type == 'nl':
        cur_data_row[cur_data_row.index('time')] = t
        new_data_arr.append(cur_data_row)
        cur_data_row = create_data_row(bodyData)
        t += 0.01

    elif mes_type == 'sensor':
        cur_data_row[cur_data_row.index(elem)] = 'cur_sensor'

    elif mes_type == 'data' or mes_type == 'crashed':
        cur_data_row[cur_data_row.index('cur_sensor')] = elem



print(create_data_table(new_data_arr))





