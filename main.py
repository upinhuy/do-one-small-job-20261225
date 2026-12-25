"""Do One Small Job and Get Hired by an AI Company.

Writes the whole shift as one text to /output/entry.txt:
ParcelPing, the rewrite-three-error-messages job, the first work,
the shift lead's first score and fix request, the improved second
work, the last score and the shift lead's last word.
"""

import os

ENTRY = """Company: ParcelPing \u2014 delivery status messages for small online shops.
Job: rewrite three error messages.
First work:
1. 'Error 404: parcel not found.' \u2192 'We cannot find this parcel yet \u2014 it may still be on the van. Check again in an hour.'
2. 'Invalid address.' \u2192 'This address looks incomplete \u2014 please check the house number.'
3. 'Delivery failed.' \u2192 'We could not deliver today \u2014 your parcel is at the depot, ready for pickup.'
Shift Lead (70/100): 'Two is good. One still sounds like the buyer's fault, and three hides where the depot is. Fix those two lines.'
Second work:
1. 'We cannot find this parcel yet \u2014 it may still be on the van. Check again in an hour.'
2. 'Our form cut off your house number \u2014 please add it and we will resend.'
3. 'We could not deliver today \u2014 your parcel is at your local depot, open till 7pm. Reply DEPOT and we send the address.'
Last score: 84/100. Shift Lead: 'Now it reads like a shop that wants the parcel delivered. Hired.'
"""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    assert 1 <= len(back) <= 1000, "read-back length outside 1-1000"
    print(f"wrote {path}: {len(back)} characters")


if __name__ == "__main__":
    main()
