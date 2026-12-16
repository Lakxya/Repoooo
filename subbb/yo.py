import subprocess

result = subprocess.run(
    ["powershell", "-Command", "Get-Process"],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print("Command executed successfully")
else:
    print("Command failed")

print(result.stdout)
print(result.stderr)