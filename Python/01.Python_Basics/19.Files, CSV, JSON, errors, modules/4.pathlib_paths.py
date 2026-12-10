from pathlib import Path
base_dir = Path(__file__).parent  
print("test", base_dir)

csv_path = "0.data.csv"
ful_path = base_dir/csv_path
print("csv", ful_path)

with open(ful_path,'r') as file:
    line = file.readline()


print(line)