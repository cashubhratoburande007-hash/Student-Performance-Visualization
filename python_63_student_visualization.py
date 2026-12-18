import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("student_data.csv")

# Bar Chart
plt.bar(data["Name"], data["Total"])

plt.title("Student Total Marks")
plt.xlabel("Student Name")
plt.ylabel("Total Marks")

plt.savefig("total_marks.png")
plt.show()

# Subject-wise Comparison
plt.plot(data["Name"], data["Python"], marker="o", label="Python")
plt.plot(data["Name"], data["Maths"], marker="o", label="Maths")

plt.title("Subject-wise Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)

plt.savefig("subject_comparison.png")
plt.show()

# bar chart for average marks anylisis
plt.bar(data["Name"], data["Average"])

plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")


plt.savefig("average_marks.png")
plt.show()

# highest marks finder
topper = data.loc[data["Total"].idxmax()]

print("Topper:", topper["Name"])
print("Highest Total Marks:", topper["Total"])
print("Average Marks:", topper["Average"])

print("\n--- Student Performance Summary ---")

print("Total Students:", len(data))

print("Class Average:", data["Average"].mean())

print("Highest Marks:", data["Total"].max())

print("Lowest Marks:", data["Total"].min())