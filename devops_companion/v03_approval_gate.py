#v03_approval_gate.py
"""v0.3 Approval Gate: a person must say yes first."""

from v02_gap_finder import find_gaps
def main() -> None:
 report = find_gaps()
 print("\n=== GAP REPORT ===")
 print(report)
 answer = input("\nApprove this plan to move on? (yes/no): ")
 answer = answer.strip().lower()
 if answer == "yes":
    print("Approved. Nothing was changed in AWS.")
 else:
    print("Not approved. Stopping. Nothing was changed.")
if __name__ == "__main__":
 main()