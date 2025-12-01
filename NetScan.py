import os
import subprocess



class NetScan:
    def ping(self,Address):
        ping_result = os.popen(f"ping {Address} /n 1").read()
        if not("unreachable" in ping_result or "timed out" in ping_result):
            return f"Connected to {Address} succeed!"
        else:
            return f"Connected to {Address} failed"

    def ScanNetwork(self,network):
        splittedAddress = (network.address).split('.')
        networkMask = network.netmask
        iteration = 0;
        createdAdress = []
        for x in networkMask.split('.'):
            if x!='255':
                for i in range(0,256):
                    createdAdress.append(str(i))
                    checkAddress = '.'.join(createdAdress)
                    if("succeed" in  self.ping(checkAddress)):
                        print(f"{checkAddress} connected")
                    if(not(i==255 and iteration!=3)):
                        createdAdress.pop()
            else:
                createdAdress.append(splittedAddress[iteration])
            iteration += 1
        combinedAddress = '.'.join(createdAdress)