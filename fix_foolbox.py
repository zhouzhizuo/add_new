import os

foolbox_path = r'C:\Users\ASUS\.conda\envs\attack-as-defense\Lib\site-packages\foolbox'
files_to_fix = [
    'attacks/gradient.py',
    'attacks/iterative_gradient.py', 
    'attacks/contrast.py',
    'attacks/blur.py',
    'attacks/blended_noise.py',
    'attacks/additive_noise.py'
]

for f in files_to_fix:
    filepath = os.path.join(foolbox_path, f)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        new_content = content.replace('from collections import Iterable', 'from collections.abc import Iterable')
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f'Fixed: {f}')
    else:
        print(f'Not found: {f}')
print('Done!')
