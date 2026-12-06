import pandas as pd

n = int(input("Enter number of students (e.g. 4): ").strip())

records = []
for i in range(n):
    data = input(f"Enter Student {i+1} (Name Marks Attendance, e.g. Rohan 85 80): ").strip().split()
    name = data[0]
    marks = float(data[1])
    attendance = float(data[2])
    records.append({"Name": name, "Marks": marks, "Attendance": attendance})

df = pd.DataFrame(records)
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

if eligible.empty:
    print("No Eligible Students")
else:
    eligible_sorted = eligible.sort_values(
        by=["Marks", "Name"], ascending=[False, True]
    )
    print(eligible_sorted.to_string(index=False))
    print(f"Total Eligible Count: {len(eligible_sorted)}")
