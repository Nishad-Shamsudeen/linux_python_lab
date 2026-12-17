import subprocess

try:
    result = subprocess.run(["ls","sss"],
                        capture_output=True,
                        check=True)
except Exception as e:
    print("Error code:",e)
# print(subprocess.CalledProcessError)
try:
    result1 = subprocess.run(["sleep","10"],timeout=5)
except Exception as timeout_exception:
    print(timeout_exception)