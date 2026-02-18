from pathlib import Path

print(Path.cwd())


##Path('new_directory').mkdir()


file = Path('my_directory') / 'data.txt'
print(file.exists())



filepath = Path('folder') / 'subfolder'
content = filepath.iterdir()



# filepath = Path('folder') / 'subfolder'
# content = list(filepath.iterdir())