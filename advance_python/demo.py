import re

str_data = 'hello 12 hi 89 howdy 34 8 9y 9'  
pattern = r'\d+'
result = re.split(pattern, str_data)
print(result)
