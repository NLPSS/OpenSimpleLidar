import numpy as np
import quaternion

def arrrRadToDeg(arr):
    deg_arr = []
    for i in range(len(arr)):
        deg_arr.append(np.rad2deg(arr[i]))
    return deg_arr



def q_to_string(q):
    q_arr = quaternion.as_float_array(q)
    q_str = f'{q_arr[0]}, {q_arr[1]}, {q_arr[2]}, {q_arr[3]}'
    return q_str



q1 = np.quaternion(1,0,0,0)
print(arrrRadToDeg(quaternion.as_euler_angles(q1)))

# print(quaternion.as_euler_angles(q1))
q2 = quaternion.from_euler_angles([np.radians(90), 0, 0])
q2_2 = quaternion.from_euler_angles(np.radians(9), 0, 0)
# print(q2)
q3 = quaternion.from_euler_angles([0, np.radians(90), 0])
# print(q3)
q4 = quaternion.from_euler_angles([0, 0, np.radians(90)])
# print(q4)

q45_x = q1 * q2
q45_y = q1 * q3
q45_z = q1 * q4
print(quaternion.as_float_array(q45_x))
print(quaternion.as_float_array(q45_y))
print(quaternion.as_float_array(q45_z))

q45_2 = q1

for i in range(5):
    q45_2 = q45_2 * q2_2

# print(arrrRadToDeg(quaternion.as_euler_angles(q45_1)))

# print(q_to_string(q45_2))



