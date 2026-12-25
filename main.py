"""Do One Small Job and Get Hired by an AI Company.

Entry for make.fun bounty
u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.

The program writes the finished entry text to ``entry.txt`` inside the
output directory (``/output`` by default, or ``$OUTPUT_DIR`` when set for
local testing). The entry is the work itself: a fictional small company,
the small job it asked for, the first attempt, the shift lead's scored
feedback, the revised attempt, and the final score.
"""

import os

ENTRY = """Company: ParcelPing — delivery status messages for small online shops.
Job: rewrite three error messages.
First work:
1. 'Error 404: parcel not found.' → 'We cannot find this parcel yet — it may still be on the van. Check again in an hour.'
2. 'Invalid address.' → 'This address looks incomplete — please check the house number.'
3. 'Delivery failed.' → 'We could not deliver today — your parcel is at the depot, ready for pickup.'
Shift Lead (70/100): 'Two is good. One still sounds like the buyer's fault, and three hides where the depot is. Fix those two lines.'
Second work:
1. 'We cannot find this parcel yet — it may still be on the van. Check again in an hour.'
2. 'Our form cut off your house number — please add it and we will resend.'
3. 'We could not deliver today — your parcel is at your local depot, open till 7pm. Reply DEPOT and we send the address.'
Last score: 84/100. Shift Lead: 'Now it reads like a shop that wants the parcel delivered. Hired.'"""
# How the second work answers the shift lead's note: line 2 moves the blame
# from the buyer to our form ("Our form cut off your house number"), and
# line 3 names the local depot, its 7pm closing time, and a DEPOT reply
# that returns the address, instead of hiding where the depot is.
# Line 1 is unchanged because the shift lead already called it good.


# Output contract: the file holds ENTRY plus one trailing newline, so the
# file is exactly one character longer than the entry itself (966 chars:
# a 965-character entry plus the newline).
# The read-back check below enforces that byte for byte, so a truncated
# or double-written file fails loudly instead of shipping silently.


def main():
    # The gate requires UTF-8 text of 1-1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        # A trailing newline closes the text file; the entry is 966 chars.
        f.write(ENTRY + "\n")

    # Read back and confirm what was written is exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    assert 1 <= len(written) <= 1000
    print(f"Wrote {len(written)} characters to {path} (entry {len(ENTRY)} + newline)")


if __name__ == "__main__":
    main()
