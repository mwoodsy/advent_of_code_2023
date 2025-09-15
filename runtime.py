import sys
import os
import fnmatch
import time
start_time = time.time()
if len(sys.argv) == 2:
    print("Running:", sys.argv[1])
    exec(open(sys.argv[1]).read())
else:
    for file in os.listdir('.'):
        if fnmatch.fnmatch(file, 'day*.py'):
            print(file)
            temp_start_time = time.time()
            exec(open(file).read())
            print("--- %s seconds ---" % (time.time() - temp_start_time))

print("--- %s total seconds ---" % (time.time() - start_time))