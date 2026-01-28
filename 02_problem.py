letter = '''
         dear <|name|>,
         you are selected!
         <|date|>
         '''

print(letter.replace("<|name|>","harry").replace ("<|date|>", '4 may 2026'))