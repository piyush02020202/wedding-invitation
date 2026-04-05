import codecs

filepath = 'index.html'

with codecs.open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('#d4af37', '#8B7500')

with codecs.open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print('Successfully replaced #d4af37 with #8B7500')
