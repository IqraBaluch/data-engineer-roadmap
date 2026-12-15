class Log_Entry:

    def __init__(self,level, message):
        self.level = level
        self.message = message


    def is_error(self):
        if self.level == 'ERROR':
            return True
            
        else:
            return False

error_entry = Log_Entry("ERROR", "could not load orders.csv")
print(error_entry.level)
print(error_entry.message)
print(error_entry.is_error())


second_error_entry = Log_Entry("ERROR", "could not load orders.csv")
print(error_entry.level)
print(error_entry.message)
print(error_entry.is_error())


info_entry = Log_Entry("INFO", "FINISED scaning data!")
print(info_entry.level)
print(info_entry.message)
print(info_entry.is_error())

entries = [error_entry, info_entry, second_error_entry]

error_count = 0
for entry in entries:
    if entry.is_error():
        error_count += 1
print(error_count)