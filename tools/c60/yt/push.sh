# push work tree /home/claude/c60up -> orphan branch tmp-c60
cd /home/claude/zkouska-a2; export GIT_INDEX_FILE=/tmp/c60.idx; rm -f /tmp/c60.idx
git --work-tree=/home/claude/c60up add -f yt-upload
T=$(git write-tree); P=$(git rev-parse -q --verify refs/remotes/origin/tmp-c60 || true)
C=$(git commit-tree $T ${P:+-p $P} -m "c60 video"); git push origin $C:refs/heads/tmp-c60 2>&1 | tail -4; echo $C
