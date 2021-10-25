import astraSDK
import time
import sys

backupInfo = astraSDK.getBackups().main(sys.argv[1])
for key1 in backupInfo:
    for key2 in backupInfo[key1]:
        if key2 == sys.argv[2]:
            while backupInfo[key1][key2][1] != "completed":
                print("\n Waiting for the Backup to complete \n")
                time.sleep(30)
                backupInfo =  astraSDK.getBackups().main(sys.argv[0])
            if backupInfo[key1][key2][1] == "completed":
                print ("\n \n Backup Completed \n \n")

