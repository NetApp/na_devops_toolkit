import sys
import astraSDK

appGet = astraSDK.getApps().main(discovered=True, cluster=sys.argv[1], namespace=sys.argv[2])

for i in appGet:
    if appGet[i][0] == sys.argv[2]:
        print(i)
        appId = i

manageApp = astraSDK.manageApp().main(appID=appId)

if manageApp:
    print ("Application Managed Successfully")

