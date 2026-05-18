import csv
import sys

csv.field_size_limit(sys.maxsize)

CSV1 = "/root/.claude/uploads/f3a603c3-26bd-4e34-944a-98ca41de1ed5/96b27f43-roofing110part1_20260518T110943544Z_OK_ONLY_MILLIONVERIFIER1779125343471.COMDefaultviewexport.csv"
CSV2 = "/root/.claude/uploads/f3a603c3-26bd-4e34-944a-98ca41de1ed5/b3cd7d32-Profilesdoport_1.csv"
OUT = "/home/user/main/output/roofing110part1_deduped.csv"

def norm(s):
    return (s or "").strip().lower()

# Build set of emails and (first, last) pairs from CSV2
emails_to_remove = set()
names_to_remove = set()
linkedins_to_remove = set()

with open(CSV2, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        email = norm(row.get("final email", ""))
        if email:
            emails_to_remove.add(email)
        fn = norm(row.get("first_name", ""))
        ln = norm(row.get("last_name", ""))
        if fn and ln:
            names_to_remove.add((fn, ln))
        prof = norm(row.get("profile_url", ""))
        if prof:
            # normalize trailing slash
            linkedins_to_remove.add(prof.rstrip("/"))

print(f"CSV2 emails: {len(emails_to_remove)}")
print(f"CSV2 name pairs: {len(names_to_remove)}")
print(f"CSV2 linkedins: {len(linkedins_to_remove)}")

removed = 0
kept = 0
removed_samples = []

with open(CSV1, "r", encoding="utf-8", newline="") as fin, \
     open(OUT, "w", encoding="utf-8", newline="") as fout:
    reader = csv.DictReader(fin)
    writer = csv.DictWriter(fout, fieldnames=reader.fieldnames, quoting=csv.QUOTE_ALL)
    writer.writeheader()
    for row in reader:
        email = norm(row.get("Email", ""))
        personal = norm(row.get("Personal Email", ""))
        fn = norm(row.get("First Name", ""))
        ln = norm(row.get("Last Name", ""))
        li = norm(row.get("LinkedIn", "")).rstrip("/")

        match = False
        reason = ""
        if email and email in emails_to_remove:
            match = True
            reason = f"email={email}"
        elif personal and personal in emails_to_remove:
            match = True
            reason = f"personal={personal}"
        elif li and li in linkedins_to_remove:
            match = True
            reason = f"linkedin={li}"
        elif fn and ln and (fn, ln) in names_to_remove:
            match = True
            reason = f"name={fn} {ln}"

        if match:
            removed += 1
            if len(removed_samples) < 10:
                removed_samples.append((row.get("First Name",""), row.get("Last Name",""), row.get("Email",""), reason))
        else:
            writer.writerow(row)
            kept += 1

print(f"Removed: {removed}")
print(f"Kept: {kept}")
print("Sample removed:")
for s in removed_samples:
    print(" ", s)
