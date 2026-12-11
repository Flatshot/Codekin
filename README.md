# Codekin
This project is meant to answer the need that Hospitals, billing companies, retailers and data teams run into where they have two systems with similar codes but no easy way to reconcile codes that mean the same thing.

The finished project will:
1. Upload and validate. Accept two CSV or Excel files (code, description, optional category) and
report duplicates, blanks, and formatting problems before matching.

2. Recommend matches. Rank the most likely matches for every code using semantic similarity
plus keyword and fuzzy text signals, with a High, Medium, or Low confidence tier.

3. Review and decide. Give the reviewer a queue where they approve, reject, pick a different
candidate, or mark "no match."

4. Learn from feedback. Use saved decisions to re-rank future recommendations so the tool
learns organization-specific relationships and does not rely only on keywords or a fixed
terminology.

5. Report findings. List redundant classifications inside each dataset, codes with no counterpart,
and one-to-many relationships.

6. Export the crosswalk. Download a CSV or Excel crosswalk with confidence, status, reviewer,
and timestamp columns.

7. Protect the data. Require sign-in for uploads, isolate each account's data, and serve
everything over HTTPS.

8. Show the path to payment. Publish pricing and a working checkout in test mode, ready for
ChiEAC to switch on.
