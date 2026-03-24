import os

def testSTO(filename):


    if not os.path.exists(filename):
        print('file do not exists')

    file_id = open(filename, 'a')
    # content = file_id.readlines()
    # for i in range(100):
    #     print(content[i])
    # print(content)

    file_id.write('\t0.0\t100500')

    return 0


a = testSTO("walking_orientations.sto")
