import os
import glob

directory = r'e:\草加カメラクラブ\kamera_club'
css_files = glob.glob(os.path.join(directory, '*.css'))

for file in css_files:
    with open(file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    with open(file, 'w', encoding='utf-8') as f:
        for line in lines:
            if 'background-size' in line:
                f.write(line)
            else:
                f.write(line.replace('1240px', '1230px'))
    print(f"Updated {file}")
