#!/usr/bin/env bash
# Creates two branches that change the same line of menu.py in different ways,
# merges the first one, and leaves the second one for you to merge.
# Run it from anywhere inside your repository:  bash p10-merge-conflicts/setup_conflict.sh
set -e
cd "$(dirname "$0")"

if [ -n "$(git status --porcelain)" ]; then
  echo "You have uncommitted changes. Commit or stash them first, then run this again."
  exit 1
fi
for b in p10-welcome-message p10-help-option; do
  if git rev-parse --verify --quiet "$b" > /dev/null; then
    echo "The branch $b already exists. Delete it with: git branch -D $b"
    exit 1
  fi
done

start=$(git rev-parse --abbrev-ref HEAD)

git checkout -q -b p10-welcome-message
sed -i 's/return "Welcome to Campus Events!"/return "Welcome to Campus Events, Mustangs!"/' menu.py
git commit -q -am "Greet users as Mustangs"

git checkout -q "$start"
git checkout -q -b p10-help-option
sed -i 's/return "Welcome to Campus Events!"/return "Welcome to Campus Events! Choose 3 for help."/' menu.py
sed -i 's/return \["1. List events", "2. Add an event", "3. Quit"\]/return ["1. List events", "2. Add an event", "3. Help", "4. Quit"]/' menu.py
git commit -q -am "Add a Help option to the menu"

git checkout -q "$start"
git merge -q --no-edit p10-welcome-message

echo
echo "Setup complete. You are on the $start branch, and p10-welcome-message is already merged."
echo "Now run this command and resolve the conflict it reports:"
echo
echo "    git merge p10-help-option"
