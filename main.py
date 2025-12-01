from  console import Console
from IpAddress import IpAdress
from NetScan import NetScan

if __name__ == '__main__':
    consol = Console()
    consol.commands()
    nscan = NetScan()
    ipaddr = IpAdress("none", "24", "none","255.255.255.0","none")
    while(not(consol.getAnswer()=="end")):
        if(consol.getAnswer()=="myip"):
            ipaddr.setInterfaces()
            ipaddr.getInterfacesList()
        if(consol.getAnswer()=='selectinterface'):
            ipaddr.getInterfacesList()
            selectedInterface = input("Wybierz jeden z powyższych interfejsów")
            ipaddr.setData(selectedInterface)
        if(consol.getAnswer()=="interfaceinfo"):
            ipaddr.getData()
        if(consol.getAnswer()=="testhost"):
            u_address = input("Podaj adres do spingowania")
            print(nscan.ping(u_address))
        if(consol.getAnswer()=="scannetwork"):
            if(not(ipaddr.address=="none")):
                nscan.ScanNetwork(ipaddr)
            else:
                print("Please select the interface")
        consol.commands()

    print("Do widzenia")

    """Do wdrożenia:
            - lista aktywnych hostów
    """

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
