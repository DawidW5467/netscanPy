import socket
import netifaces
from torch.nn.parallel.comm import broadcast


class IpAdress:
    def __init__(self, adress, prefix, interfaceName, netmask,broadcast):
        self.interfaceName =  interfaceName
        self.address = adress
        self.prefix = prefix
        self.netmask = netmask
        self.broadcast = broadcast
        self.interfacesList = []

    def countHost(self):
        n = 32 - int(self.prefix)
        return (2**n)-2

    def getInterfacesList(self):
        if not self.interfacesList:
            self.setInterfaces()
        counter = 0;
        for i in self.interfacesList:
            print(f"{counter}. Interfejs {i} \n")
            counter += 1

    def setInterfaces(self):
        interfaces = netifaces.interfaces()
        for n in interfaces:
            i = netifaces.ifaddresses(n)
            if netifaces.AF_INET in i:
                self.interfacesList.append(i[netifaces.AF_INET][0])

    def setPrefix(self,netmask):
        octets = netmask.split(".")
        sum = 0
        for i in octets:
            i = bin(int(i))[2:]
            for j in i:
                sum+= int(j)
        return sum


    def setData(self,interface_number):
        interface_number = int(interface_number)
        selectedInterface = self.interfacesList[interface_number]
        self.address = selectedInterface['addr']
        self.netmask = selectedInterface['netmask']
        self.broadcast = selectedInterface['broadcast']
        self.prefix = self.setPrefix(self.netmask)

    def getData(self):
        print(f"Adress IPv4 {self.address}\n prefiks {self.prefix}\n maska sieciowa {self.netmask}\n adres rozgłoszeniowy {self.broadcast}\n liczba możliwych hostów {self.countHost()}")






