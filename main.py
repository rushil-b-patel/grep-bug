import subprocess

line = input("paste the line here: ").strip() or 'const currentList = closestElement(node, "ul, ol");'
path = input("Enter the path of the codebase: ").strip() or "/Users/rushil/Rushil/work/odoo"
branches = ["origin/17.0", "origin/18.0", "origin/19.0", "origin/20.0",  "origin/master"]
result = subprocess.run(
    [
        "git", "-C", path,
        "grep", "-nF", "-e", line,
        *branches,
        "--", "addons"
    ],
    capture_output=True,
    text=True,
    check=False
)

found = {}
for branch in branches:
    found[branch.split("/")[1]] = []

if result.returncode == 0:
    for row in result.stdout.splitlines():
        branch, file, line, *_ = row.split(":")
        found[branch.split("/")[1]].append((file, line))

    print(found)

elif result.returncode == 1:
    print("Not found :)")
else:
    print(result.stderr)
