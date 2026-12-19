class Playlist:
    def __init__ (self,item):
             self.item = item

    def __len__(self):
         return len(self.item)

obj = Playlist(["q","b","v"])
print(len(obj))