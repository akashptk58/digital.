import os
print("Files:", os.listdir('.'))
if os.path.exists("index.html"):
    print("index.html size:", os.path.getsize("index.html"))