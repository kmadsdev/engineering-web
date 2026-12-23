# Makes records.tsv from the Git history of three public repositories. Clone them first, without their files:
#   git clone --filter=blob:none --no-checkout https://github.com/alphagov/govuk-aws   (then cosmos/cosmos-sdk
#   and ministryofjustice/cloud-platform)
# Run: python3 history.py FOLDER_WITH_THE_CLONES > records.tsv        (Git fetches the records themselves when it needs them)
import re, subprocess, sys

REPOS = {"govuk-aws": ("docs/architecture/decisions/", "81ee9f6e91fd8692fbf751ecf980c671c13aa3c0"),
         "cosmos-sdk": ("docs/architecture/", "c080468085b367bc39e3dd3d8062118e0178cb8e"),
         "cloud-platform": ("architecture-decision-record/", "4dadd1881d98bc4b66d097b45eb9115da78f1c8b")}

def git(repo, *args):
    return subprocess.run(["git", "-C", f"{sys.argv[1]}/{repo}", *args], capture_output=True, text=True, check=True).stdout

def status_of(text):
    """The first words below the heading Status, without pictures and bullets."""
    part = re.search(r"^#+ *Status\s*\n(.*?)(?=^#|\Z)", text, re.S | re.M | re.I)
    return re.sub(r"[^\w\[\]() .:-]", "", " ".join(part[1].split()))[:60].strip(" -") if part else "none"

print("repo\tnumber\tfirst\tstatus")
for repo, (folder, commit) in REPOS.items():
    print(f"# {repo} at {commit}, last commit {git(repo, 'log', '-1', '--format=%as', commit).strip()}")
    years = [day[:4] for day in git(repo, "log", "--format=%as", commit).splitlines()]
    print(f"# commits {repo} " + " ".join(f"{y}:{years.count(y)}" for y in sorted(set(years))))
    first = {}                                             # file name without its folder: the day it appeared
    log = git(repo, "log", "--reverse", "--no-renames", "--diff-filter=A", "--name-only", "--format=@%as", commit)
    for line in log.splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line.endswith(".md"):
            first.setdefault(line.split("/")[-1], day)
    for path in git(repo, "ls-tree", "--name-only", commit, folder).splitlines():
        name = path.split("/")[-1]
        number = re.match(r"(?:adr-)?(\d{3,4})-.*\.md$", name, re.I)
        if number and "annex" not in name:                 # two annexes of ADR-050 aren't records
            print(repo, int(number[1]), first[name], status_of(git(repo, "show", f"{commit}:{path}")), sep="\t")
