import math as m





def q_rot(q, degX=0, degY=0, degZ=0):
    radX = m.radians(degX) / 2
    radY = m.radians(degY) / 2
    radZ = m.radians(degZ) / 2
    q[0] = m.cos(radX) * m.cos(radY) * m.cos(radZ) + m.sin(radX) * m.sin(radY) * m.sin(radZ)
    q[1] = m.sin(radX) * m.cos(radY) * m.cos(radZ) - m.cos(radX) * m.sin(radY) * m.sin(radZ)
    q[2] = m.cos(radX) * m.sin(radY) * m.cos(radZ) + m.sin(radX) * m.cos(radY) * m.sin(radZ)
    q[3] = m.cos(radX) * m.cos(radY) * m.sin(radZ) + m.sin(radX) * m.sin(radY) * m.cos(radZ)

    return q
q = [1,0,0,0]
q_rot(q, 90)
