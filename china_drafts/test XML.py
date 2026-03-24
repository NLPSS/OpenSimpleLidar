import xml.etree.ElementTree as ET
tree = ET.parse('ik_MV_test.xml')
root = tree.getroot()[0]
print(root.tag)
print(root[0].tag)

for child in root:
    print(child.tag, child.attrib, child.text)
    child.text = "123123123"




tree.write('testXML.xml')



