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