import sys
import astraSDK

appGet = astraSDK.getApps().main(cluster=sys.argv[1], namespace=sys.argv[2])

for i in appGet:
    if appGet[i][0] == sys.argv[2]:
        print(i)
        appId = i

snapId = astraSDK.takeSnap().main(appID=appId, snapName=sys.argv[3])
