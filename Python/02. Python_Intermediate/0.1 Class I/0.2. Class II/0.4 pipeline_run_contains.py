class PipelineRun:
    def __init__(self, processed_files):
        self.processed_files = set(processed_files)

    def __contains__(self, filename):
        return filename in self.processed_files


run = PipelineRun(["orders.csv", "customers.csv"])

print("orders.csv" in run)    # True
print("payments.csv" in run)  # False


"""
The code creates a PipelineRun object that remembers which files it processed. Then it lets you check a filename with in.
1. Create the object. run = PipelineRun(["orders.csv", "customers.csv"]) passes the list of filenames to __init__. Inside __init__, self refers to this new run.
2. Store the filenames. self.processed_files = set(processed_files) turns the list into a set and saves it on the object. A set is useful here because we want to check whether a filename is present.
3. Handle in. When you write "orders.csv" in run, Python calls run.__contains__("orders.csv"). Inside that method, filename is "orders.csv", and return filename in self.processed_files checks the stored set.
So the first print gives True because "orders.csv" is in the set. The second gives False because "payments.csv" is absent.

"""