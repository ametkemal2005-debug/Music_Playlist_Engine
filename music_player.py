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
    def __repr__(self):
        return f"Song(id={self.id!r}, title={self.title!r}, artist={self.artist!r}, album={self.album!r}, duration={self.duration}s)"
        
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
        if self.is_duplicate(song.id):
            print("Duplicate ids are not allowed.")
            return False

        node = Singlelinkedlistnode(song)
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            return True

        self.tail.next = node
        self.tail = node
        return True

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
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.next is None:
            print("End of playlist reached.")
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
            print("Playlist is empty.")
            return None

        prev = None
        curr = self.head

        while curr is not None and curr.song.id != song_id:
            prev = curr
            curr = curr.next

        if curr is None:
            print("song id not found")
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
            self.current = curr.next if curr.next is not None else prev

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
           print ("Invalid position")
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
    
class Doublylinkedlistnode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None


class Doublylinkedlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None

    def is_duplicate(self, song_id):
        curr = self.head
        while curr is not None:
            if curr.song.id == song_id:
                return True
            curr = curr.next
        return False

    def length(self):
        count = 0
        curr = self.head
        while curr is not None:
            count += 1
            curr = curr.next
        return count

    def add_song(self, song):
        if self.is_duplicate(song.id):
            return False

        node = Doublylinkedlistnode(song)
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        return True

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def search_song(self, title):
        target = title.lower()
        matches = []
        curr = self.head
        while curr is not None:
            if curr.song.title.lower() == target:
                matches.append(curr.song)
            curr = curr.next
        return matches

    def next_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.next is None:
            print("End of playlist reached.")
            return None
        self.current = self.current.next
        return self.current.song
    
    def previous_song(self):
        if self.current is None:
            print("Playlist is empty.")
            return None
        if self.current.prev is None:
            print("Start of playlist reached.")
            return None
        self.current = self.current.prev
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("Empty playlist.")
            return

        curr = self.head
        while curr is not None:
            print(curr.song)
            curr = curr.next

    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty.")
            return None

        curr = self.head
        while curr is not None and curr.song.id != song_id:
            curr = curr.next

        if curr is None:
            print("song id not found")
            return None

        if curr is self.head and curr is self.tail:
            self.head = None
            self.tail = None
        elif curr is self.head:
            self.head = curr.next
            self.head.prev = None
        elif curr is self.tail:
            self.tail = curr.prev
            self.tail.next = None
        else:
            curr.prev.next = curr.next
            curr.next.prev = curr.prev

        if self.current is curr:
            if curr.next is not None:
                self.current = curr.next
            elif curr.prev is not None:
                self.current = curr.prev
            else:
                self.current = None

        curr.next = None
        curr.prev = None
        return curr.song

    def reverse_playlist(self):
        if self.head is None or self.head is self.tail:
            return

        curr = self.head
        while curr is not None:
            curr.prev, curr.next = curr.next, curr.prev
            curr = curr.prev

        self.head, self.tail = self.tail, self.head

    def insert_song(self, index, song):
        if self.is_duplicate(song.id):
            return False

        size = self.length()
        if index < 0 or index > size:
            print ("Invalid position")
            return False

        node = Doublylinkedlistnode(song)

        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            return True

        if index == 0:
            node.next = self.head
            self.head.prev = node
            self.head = node
            return True

        if index == size:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
            return True

        curr = self.head
        for _ in range(index):
            curr = curr.next

        prev_node = curr.prev
        prev_node.next = node
        node.prev = prev_node
        node.next = curr
        curr.prev = node
        return True

    def total_duration(self):
        total = 0
        curr = self.head
        while curr is not None:
            total += curr.song.duration
            curr = curr.next
        return total

class Circularsinglylinkedlistnode:
    def __init__(self, song):
        self.song = song
        self.next = None


class Circularsinglylinkedlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
    def is_duplicate(self, song_id):
        if self.head is None:
            return False

        curr = self.head
        while True:
            if curr.song.id == song_id:
                return True
            curr = curr.next
            if curr is self.head:
                break
        return False

    def length(self):
        if self.head is None:
            return 0

        count = 0
        curr = self.head
        while True:
            count += 1
            curr = curr.next
            if curr is self.head:
                break
        return count

    def current_song(self):
        if self.current is None:
            return None
        return self.current.song

    def search_song(self, title):
        matches = []
        if self.head is None:
            return matches

        target = title.lower()
        curr = self.head
        while True:
            if curr.song.title.lower() == target:
                matches.append(curr.song)
            curr = curr.next
            if curr is self.head:
                break
        return matches
    def add_song(self, song):
        if self.is_duplicate(song.id):
            return False

        node = Circularsinglylinkedlistnode(song)
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            node.next = node
        else:
            node.next = self.head
            self.tail.next = node
            self.tail = node
        return True

    def insert_song(self, index, song):
        if self.is_duplicate(song.id):
            return False

        size = self.length()
        if index < 0 or index > size:
            print ("Invalid position")
            return False

        node = Circularsinglylinkedlistnode(song)

        # Empty playlist
        if self.head is None:
            self.head = node
            self.tail = node
            self.current = node
            node.next = node
            return True

        if index == 0:
            node.next = self.head
            self.head = node
            self.tail.next = self.head
            return True

        if index == size:
            node.next = self.head
            self.tail.next = node
            self.tail = node
            return True

        # Insert in the middle
        curr = self.head
        for _ in range(index - 1):
            curr = curr.next

        node.next = curr.next
        curr.next = node
        return True
    def remove_song(self, song_id):
        if self.head is None:
            print("Playlist is empty.")
            return None

        prev = self.tail
        curr = self.head
        found = False

        while True:
            if curr.song.id == song_id:
                found = True
                break
            prev = curr
            curr = curr.next
            if curr is self.head:
                break

        if not found:
            print("Song ID not found.")
            return None

        # Only one node in the circular list
        if curr is self.head and curr is self.tail:
            self.head = None
            self.tail = None
            self.current = None
        else:
            prev.next = curr.next
            if curr is self.head:
                self.head = curr.next
            if curr is self.tail:
                self.tail = prev
            if self.current is curr:
                self.current = curr.next

        curr.next = None
        return curr.song
    def next_song(self):
        if self.current is None:
            return None
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        if self.head is None:
            print("Empty playlist.")
            return

        curr = self.head
        while True:
            print(curr.song)
            curr = curr.next
            if curr is self.head:
                break
    def reverse_playlist(self):
        if self.head is None or self.head is self.tail:
            return

        old_head = self.head
        prev = self.tail
        curr = self.head

        while True:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
            if curr is self.head:
                break

        self.head = prev
        self.tail = old_head
        self.tail.next = self.head

    def total_duration(self):
        if self.head is None:
            return 0

        total = 0
        curr = self.head
        while True:
            total += curr.song.duration
            curr = curr.next
            if curr is self.head:
                break
        return total