import io
import threading
from contextlib import redirect_stdout

from music_player import (
    Song,
    Singlelinkedlist,
    Doublylinkedlist,
    Circularsinglylinkedlist,
)

VARIANTS = [Singlelinkedlist, Doublylinkedlist, Circularsinglylinkedlist]


# helpers
def song(i, title=None, duration=None):
    return Song(i, title or f"Song {i}", "Artist", "Album",
                duration if duration is not None else 100 * i)


def make(cls, n):
    pl = cls()
    for i in range(1, n + 1):
        assert pl.add_song(song(i)) is True
    return pl


def ids(pl):
    out, curr = [], pl.head
    limit = 1000
    while curr is not None and limit > 0:
        out.append(curr.song.id)
        curr = curr.next
        if curr is pl.head:
            break
        limit -= 1
    return out


def check(pl, expected):
    cls = type(pl)
    assert ids(pl) == expected, f"{cls.__name__}: {ids(pl)} != {expected}"
    assert pl.length() == len(expected)

    if not expected:
        assert pl.head is None and pl.tail is None and pl.current is None
        return

    assert pl.head.song.id == expected[0]
    assert pl.tail.song.id == expected[-1]

    if cls is Circularsinglylinkedlist:
        assert pl.tail.next is pl.head, "tail must point back to head"
    else:
        assert pl.tail.next is None, "tail.next must be None"

    if cls is Doublylinkedlist:
        assert pl.head.prev is None, "head.prev must be None"
        back, curr = [], pl.tail
        while curr is not None:
            back.append(curr.song.id)
            curr = curr.prev
        assert back == expected[::-1], f"backward {back} != {expected[::-1]}"


def current_id(pl):
    s = pl.current_song()
    return None if s is None else s.id


def output_of(func, *args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        result = func(*args)
    return result, buf.getvalue()


def finishes(func, *args, timeout=2):
    box = {}
    t = threading.Thread(target=lambda: box.update(r=func(*args)), daemon=True)
    t.start()
    t.join(timeout)
    assert not t.is_alive(), f"{func.__name__} did not terminate"
    return box.get("r")

# Song model
def test_song_validation():
    song(1)
    Song("abc", "T", "A", "B", 10)  
    for bad_duration in (0, -5, 3.5, "100", None, True):
        try:
            Song(1, "T", "A", "B", bad_duration)
            assert False, f"duration {bad_duration!r} should be rejected"
        except ValueError:
            pass
    for bad_id in (1.5, None, True, [1]):
        try:
            Song(bad_id, "T", "A", "B", 10)
            assert False, f"id {bad_id!r} should be rejected"
        except ValueError:
            pass


# empty / single node
def test_empty_playlist():
    for cls in VARIANTS:
        pl = cls()
        check(pl, [])
        assert pl.current_song() is None
        assert pl.next_song() is None
        assert pl.search_song("x") == []
        assert pl.total_duration() == 0
        assert pl.remove_song(1) is None
        pl.reverse_playlist()
        check(pl, [])
        _, out = output_of(pl.display_playlist)
        assert "Empty" in out
    d = Doublylinkedlist()
    assert d.previous_song() is None


def test_single_node():
    for cls in VARIANTS:
        pl = make(cls, 1)
        check(pl, [1])
        assert current_id(pl) == 1
        pl.reverse_playlist()
        check(pl, [1])
        assert current_id(pl) == 1
        assert pl.remove_song(1).id == 1
        check(pl, [])


def test_add_and_duplicates():
    for cls in VARIANTS:
        pl = make(cls, 3)
        check(pl, [1, 2, 3])
        assert current_id(pl) == 1, "first insertion selects the song"
        assert pl.add_song(song(2, "Other")) is False
        check(pl, [1, 2, 3])
        assert pl.add_song(song(4, "Song 1")) is True  
        check(pl, [1, 2, 3, 4])
        assert current_id(pl) == 1, "later adds keep the selection"


def test_string_ids():
    for cls in VARIANTS:
        pl = cls()
        pl.add_song(Song("a", "T", "A", "B", 10))
        pl.add_song(Song("b", "T", "A", "B", 20))
        assert pl.add_song(Song("a", "X", "A", "B", 30)) is False
        assert pl.remove_song("a").id == "a"
        assert pl.total_duration() == 20


# insertion
def test_insert_positions():
    for cls in VARIANTS:
        pl = make(cls, 3)
        assert pl.insert_song(0, song(10)) is True        
        check(pl, [10, 1, 2, 3])
        assert pl.insert_song(2, song(11)) is True        
        check(pl, [10, 1, 11, 2, 3])
        assert pl.insert_song(5, song(12)) is True        
        check(pl, [10, 1, 11, 2, 3, 12])
        assert current_id(pl) == 1, "insertions preserve the selection"


def test_insert_into_empty():
    for cls in VARIANTS:
        pl = cls()
        assert pl.insert_song(0, song(1)) is True
        check(pl, [1])
        assert current_id(pl) == 1


def test_insert_rejections():
    for cls in VARIANTS:
        pl = make(cls, 3)
        assert pl.insert_song(-1, song(10)) is False
        assert pl.insert_song(4, song(10)) is False       
        assert pl.insert_song(1, song(2)) is False        
        check(pl, [1, 2, 3])
        empty = cls()
        assert empty.insert_song(1, song(1)) is False
        check(empty, [])


# remove
def test_remove_head_middle_tail():
    for cls in VARIANTS:
        pl = make(cls, 5)
        assert pl.remove_song(1).id == 1
        check(pl, [2, 3, 4, 5])
        assert pl.remove_song(3).id == 3
        check(pl, [2, 4, 5])
        assert pl.remove_song(5).id == 5
        check(pl, [2, 4])


def test_remove_missing_id_reports():
    for cls in VARIANTS:
        pl = make(cls, 3)
        result, out = output_of(pl.remove_song, 99)
        assert result is None and out.strip() != ""
        check(pl, [1, 2, 3])
        _, out = output_of(cls().remove_song, 1)
        assert out.strip() != "", "empty-list removal should be reported"


def test_remove_current_selects_successor():
    for cls in VARIANTS:
        pl = make(cls, 3)
        pl.remove_song(1)                   # current was song 1 (head)
        assert current_id(pl) == 2
        pl = make(cls, 3)
        pl.next_song()                      # current = 2 (middle)
        pl.remove_song(2)
        assert current_id(pl) == 3


def test_remove_current_tail_selects_predecessor_or_wraps():
    for cls in (Singlelinkedlist, Doublylinkedlist):
        pl = make(cls, 3)
        pl.next_song()
        pl.next_song()                   
        pl.remove_song(3)
        assert current_id(pl) == 2, f"{cls.__name__}: expected predecessor"
        check(pl, [1, 2])
    pl = make(Circularsinglylinkedlist, 3)
    pl.next_song()
    pl.next_song()                         
    pl.remove_song(3)
    assert current_id(pl) == 1, "circular successor of the tail is the head"
    check(pl, [1, 2])


def test_remove_non_current_keeps_selection():
    for cls in VARIANTS:
        pl = make(cls, 3)
        pl.next_song()                  
        pl.remove_song(3)
        assert current_id(pl) == 2
        pl.remove_song(1)
        assert current_id(pl) == 2


# navigation
def test_next_song_linear_boundary():
    for cls in (Singlelinkedlist, Doublylinkedlist):
        pl = make(cls, 3)
        assert pl.next_song().id == 2
        assert pl.next_song().id == 3
        result, out = output_of(pl.next_song)
        assert result is None and out.strip() != "", "boundary must be reported"
        assert current_id(pl) == 3, "current unchanged at the end"


def test_previous_song_doubly():
    pl = make(Doublylinkedlist, 3)
    result, out = output_of(pl.previous_song)
    assert result is None and out.strip() != ""
    assert current_id(pl) == 1, "current unchanged at the start"
    pl.next_song()
    pl.next_song()
    assert pl.previous_song().id == 2
    assert pl.previous_song().id == 1


def test_circular_navigation_wraps():
    pl = make(Circularsinglylinkedlist, 3)
    assert pl.next_song().id == 2
    assert pl.next_song().id == 3
    assert pl.next_song().id == 1, "advancing from the last song selects the first"
    single = make(Circularsinglylinkedlist, 1)
    assert single.next_song().id == 1


# search
def test_search_case_insensitive():
    for cls in VARIANTS:
        pl = make(cls, 3)
        pl.add_song(song(4, "song 2"))
        pl.add_song(song(5, "Different"))
        assert [s.id for s in pl.search_song("SONG 2")] == [2, 4]
        assert [s.id for s in pl.search_song("different")] == [5]
        assert pl.search_song("missing") == []


# duration / display
def test_total_duration():
    for cls in VARIANTS:
        pl = make(cls, 3)                   # 100 + 200 + 300
        assert pl.total_duration() == 600
        pl.remove_song(2)
        assert pl.total_duration() == 400


def test_display_playlist_order():
    for cls in VARIANTS:
        pl = make(cls, 3)
        _, out = output_of(pl.display_playlist)
        assert len(out.strip().splitlines()) == 3


# reverse
def test_reverse():
    for cls in VARIANTS:
        pl = make(cls, 4)
        pl.next_song()                      
        pl.reverse_playlist()
        check(pl, [4, 3, 2, 1])
        assert current_id(pl) == 2, "reversal preserves the selection"
        pl.reverse_playlist()
        check(pl, [1, 2, 3, 4])
        two = make(cls, 2)
        two.reverse_playlist()
        check(two, [2, 1])


def test_reverse_does_not_swap_records():
    for cls in VARIANTS:
        pl = make(cls, 3)
        nodes_before = {}
        curr = pl.head
        for _ in range(3):
            nodes_before[curr.song.id] = curr
            curr = curr.next
        pl.reverse_playlist()
        curr = pl.head
        for _ in range(3):
            assert nodes_before[curr.song.id] is curr, "nodes must be re-linked"
            curr = curr.next


# circular termination
def test_circular_traversal_terminates():
    for n in (1, 2, 5):
        pl = make(Circularsinglylinkedlist, n)
        assert finishes(pl.length) == n
        assert finishes(pl.total_duration) == sum(100 * i for i in range(1, n + 1))
        assert finishes(pl.search_song, "Song 1")[0].id == 1
        assert finishes(pl.search_song, "nothing") == []
        assert finishes(pl.is_duplicate, 999) is False
        buf = io.StringIO()
        with redirect_stdout(buf):
            finishes(pl.display_playlist)
        assert len(buf.getvalue().strip().splitlines()) == n, "each node exactly once"
        finishes(pl.reverse_playlist)
        assert finishes(pl.length) == n


#  spec demonstration
def test_spec_demo_scenario():
    def abc(cls):
        pl = cls()
        pl.add_song(Song(1, "A", "x", "y", 180))
        pl.add_song(Song(2, "B", "x", "y", 240))
        pl.add_song(Song(3, "C", "x", "y", 200))
        return pl

    for cls in VARIANTS:
        pl = abc(cls)
        assert pl.total_duration() == 620
        check(pl, [1, 2, 3])
        pl.next_song()                      
        pl.remove_song(2)
        check(pl, [1, 3])
        assert current_id(pl) == 3
        assert pl.total_duration() == 380
        pl.reverse_playlist()
        check(pl, [3, 1])
        assert current_id(pl) == 3

    s = abc(Singlelinkedlist)
    s.next_song(); s.next_song()
    _, out = output_of(s.next_song)
    assert out.strip() != "" and current_id(s) == 3

    d = abc(Doublylinkedlist)
    d.next_song()
    assert d.next_song().id == 3
    assert d.previous_song().id == 2

    c = abc(Circularsinglylinkedlist)
    c.next_song(); c.next_song()
    assert c.next_song().id == 1



if __name__ == "__main__":
    tests = [(k, v) for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for name, fn in tests:
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                fn()
            print(f"PASS  {name}")
        except AssertionError as e:
            failed += 1
            print(f"FAIL  {name}: {e}")
        except Exception as e:
            failed += 1
            print(f"ERROR {name}: {type(e).__name__}: {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} tests passed.")
    raise SystemExit(1 if failed else 0)