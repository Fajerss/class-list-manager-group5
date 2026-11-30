# Class List Manager - Group5
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====
# Written by: fajr alangari (task 1)
def count_names(names):
    return len(names)
# Written by: Reem ALarifi (task 2)
def search_name(names, name):
    return name in names
#Written by: Ghala (task 3)
def sort_names(names):
    return sorted(names)
def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Sorted names:", sort_names(names))
    # Each student calls her function here, for example:
    # print("Number of names:", count_names(names))
    print("Number of names:",count_names(names))
    print("Search name:", search_name(names, "Reem"))
main()
