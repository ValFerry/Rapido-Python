import os
os.environ['DISPLAY'] = ':0'

with open('sistema_cadastro_alunos.gui.py') as f:
    exec(f.read())
