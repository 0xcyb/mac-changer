import subprocess
import optparse
import re


#This part is a Reader to Take the network interface and the New Mac Address from the user :
parser=optparse.OptionParser()
parser.add_option("-i", "--interface" ,dest="nic" ,help="The name of interface")
parser.add_option("-m","--newmac",dest="mac" ,help="The new Mac address ")
options,arguments=parser.parse_args()
if not options.mac or not options.nic :
    print("[-]Missed arguments...")
    print("[-]Use -h or --help to get the help menu")
    # if not options.nic :
    #     print("[-]Enter the interface you want to change its mac address ")
    # if not options.mac :
    #     print("[-]Enter the New Mac address you want to set ")
    exit()
    # parser.error("type -h for help")

#This part includes the system Commands which will be used to change the Mac address :
subprocess.call("ifconfig " + options.nic +" down",shell=True)
subprocess.call("ifconfig " + options.nic +" hw ether "+ options.mac,shell=True)
subprocess.call("ifconfig " + options.nic +" up",shell=True)
# First way to Check if the process Ended Successfully :
nmac_check = subprocess.check_output("ifconfig "+ options.nic +" | grep ether | tr -s \" \" | cut -d \" \" -f3 ",shell=True)
nmac_check = nmac_check.decode().strip()
# if nmac_check == options.mac :
#     print ("[+]Mac address of "+ options.nic +" is Changed Successfully to " + options.mac )
# else :
#     print ("[-]Something Went Wrong ...")

# Second way of Checking if the process ended Successfully : (using regex library )
newMac=re.search ("\\w\\w:\\w\\w:\\w\\w:\\w\\w:\\w\\w:\\w\\w",nmac_check)
if newMac[0] == options.mac :
 print ("[+]the new mac address is "+ newMac[0])
else :
 print ("[-]Something Went Wrong...")

