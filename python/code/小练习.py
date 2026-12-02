import os

source = '第三章/Medea/路飞.jpg'
target = '第三章/Media'

if not os.path.isdir(target):
    os.makedirs(target)

with open(source, 'rb') as f1, open(target + '/路飞.jpg', 'wb') as f2:
    while True:
        chunk = f1.read(1024)
        if not chunk:
            break
        f2.write(chunk)
    print("复制完成")


