import re
title= input("eneter a  blog  title:")
title = title.lower()
title = re.sub(r'[^a-z0-9]',"",title)
title = title.replace("","-")
print("slug:",title)