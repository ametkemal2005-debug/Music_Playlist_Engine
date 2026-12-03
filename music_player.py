class Song:
    def __init__(self, id, title, artist, album, duration):
        self.id=id
        self.title= title
        self.artist= artist
        self.album= album 

        if isinstance(duration, int) and not isinstance(duration, bool) and duration >0:
            self.duration= duration
        else:
            raise ValueError
        
        if (isinstance(id, int) or isinstance(id, str)) and not isinstance(id, bool):
            self.id= id
        else:
            raise ValueError
        
class Singlelinkedlistnode:
    def __init__(self, song, next= None):
        self.song=song
        self.next=next

class Singlelinkedlist:
    def __init__(self, head= None, tail= None, current=None):
        self.head=head
        self.tail=tail
        self.current=current

    def is_duplicate(self, new_id):
        curr = self.head
        while curr is not None:
            if curr.song.id == new_id:
                return True
            curr= curr.next
        return False
    
    def length(self):
        curr = self.head
        count = 0
        while curr is not None:
            count+=1
            curr = curr.next
        return count
    
    def current_song(self):
        if self.current is not None:
            return self.current.song
        return None

    def add_song(self, song):
        node = Singlelinkedlistnode(song)
        if self.is_duplicate(song.id):
             return "Duplicate ids are not allowed"
        if self.head is None:
            self.head= node
            self.tail= node
            self.current= node
            return
    
        self.tail.next= node
        self.tail=node

    def search_song(self, title):
        matches = []
        curr = self.head
        target = title.lower()

        while curr is not None:
            if curr.song.title.lower() == target:
                matches.append(curr.song)
            curr = curr.next

        return matches

    def next_song(self):
        if self.current is None or self.current.next is None :
            return None
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        curr= self.head
        if self.head is None:
            print("Empty playlist.")
            return
        while curr is not None:
            print(curr.song)
            curr=curr.next
        return
    def remove_song(self, song_id):
        if self.head is None:
            return None

        prev = None
        curr = self.head

        while curr is not None and curr.song.id != song_id:
            prev = curr
            curr = curr.next

        if curr is None:
            return None

        if curr is self.head and curr is self.tail:
            self.head = None
            self.tail = None
        elif curr is self.head:
            self.head = curr.next
        elif curr is self.tail:
            prev.next = None
            self.tail = prev
        else:
            prev.next = curr.next

        if self.current is curr:
            self.current = curr.next if curr.next is not None else self.head

        curr.next = None
        return curr.song
    def reverse_playlist(self):
        if self.head is None or self.head is self.tail:
            return

        old_head = self.head
        prev = None
        curr = self.head

        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        self.head = prev
        self.tail = old_head
    def insert_song(self, index, song):
        if self.is_duplicate(song.id):
            return False

        size = self.length()
        if index < 0 or index > size:
            return False

        node = Singlelinkedlistnode(song)

    # Empty playlist
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            return True

        if index == 0:
            node.next = self.head
            self.head = node
            return True

        if index == size:
            self.tail.next = node
            self.tail = node
            return True

        curr = self.head
        for _ in range(index - 1):
            curr = curr.next

        node.next = curr.next
        curr.next = node
        return True
    def total_duration(self):
        total = 0
        curr = self.head

        while curr is not None:
            total += curr.song.duration
            curr = curr.next

        return total