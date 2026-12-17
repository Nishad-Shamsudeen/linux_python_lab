import argparse

parser = argparse.ArgumentParser(description = "My First CLI Tool build with python")

parser.add_argument("name")
parser.add_argument("--package",default="30 Lpa")
parser.add_argument("--verbose",action="store_true")
args=parser.parse_args()

print("Name :",args.name)
print("Salary :",args.package)
print("ON/OFF :",args.verbose)