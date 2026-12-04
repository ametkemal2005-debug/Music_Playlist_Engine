from music_player import (
    Song,
    Singlelinkedlist,
    Doublylinkedlist,
    Circularsinglylinkedlist,
)


def run_playlist_demo(name, playlist, supports_previous=False, is_circular=False):
    print("=" * 68)
    print(f"DEMO: {name}")
    print("=" * 68)

    s1 = Song(1, "Aykebdm Wey", "Tamrat Desta", "Kanchi Aybeltm", 180)
    s2 = Song(2, "Keteleyayen", "Madingo Afewerk", "Ayderegm", 210)
    s3 = Song(3, "Lik Endayehush", "Girma Tefera", "Album not specified", 195)
    s4 = Song(4, "Salaysh", "Bezuayehu Demissie", "Album not specified", 220)

    duplicate = Song(2, "Keteleyayen", "Madingo Afewerk", "Ayderegm", 210)

    print("\n1. ADDING SONGS AND CHECKING DUPLICATE IDs")
    for song in (s1, s2, s3, duplicate):
        added = playlist.add_song(song)
        print(f"   Add {song.title} — {song.artist} (ID {song.id}): {added}")

    assert playlist.length() == 3, "Duplicate ID should not be added."
    assert playlist.total_duration() == 585

    print("\n2. INSERTING A SONG AT POSITION 1")
    inserted = playlist.insert_song(1, s4)
    print(f"   Insert {s4.title} at index 1: {inserted}")
    assert inserted is True
    assert playlist.length() == 4
    assert playlist.total_duration() == 805
    print(f"   Playlist length: {playlist.length()}")
    print(f"   Total duration: {playlist.total_duration()} seconds")
    playlist.display_playlist()

    print("\n3. CASE-INSENSITIVE SEARCH")
    matches = playlist.search_song("aykebdm wey")
    print("   Search for 'aykebdm wey':")
    for match in matches:
        print("   Match:", match)
    assert len(matches) == 1 and matches[0].id == 1

    print("\n4. PLAYBACK NAVIGATION")
    print("   Current:", playlist.current_song())
    print("   Next:", playlist.next_song())
    print("   Next:", playlist.next_song())

    if is_circular:
        print("   Next:", playlist.next_song())
        wrapped = playlist.next_song()
        print("   Wrap-around to first song:", wrapped)
        assert wrapped.id == 1
        assert playlist.current_song().id == 1
    else:
        if supports_previous:
            print("   Previous:", playlist.previous_song())
            print("   Previous:", playlist.previous_song())
            assert playlist.current_song().id == 1
        else:
            playlist.next_song()  # s3
            at_end = playlist.next_song()  # boundary, remains at s3
            print("   Attempt to move beyond the final song:", at_end)
            assert playlist.current_song().id == 3

    print("\n5. REVERSING THE PLAYLIST")
    selected_before_reverse = playlist.current_song()
    playlist.reverse_playlist()
    playlist.display_playlist()
    print("   New head:", playlist.head.song if playlist.head else None)
    print("   New tail:", playlist.tail.song if playlist.tail else None)
    assert playlist.current_song() is selected_before_reverse, (
        "Reversing must preserve the selected song."
    )

    if is_circular:
        assert playlist.tail.next is playlist.head, (
            "Circular tail must point to the head after reversal."
        )
    elif supports_previous:
        assert playlist.head.prev is None
        assert playlist.tail.next is None

    print("\n6. REMOVING SONGS")
    removed = playlist.remove_song(4)
    print("   Remove ID 4:", removed)
    missing = playlist.remove_song(99)
    print("   Remove missing ID 99:", missing)
    assert removed is not None and removed.id == 4
    assert missing is None
    assert playlist.length() == 3
    assert playlist.total_duration() == 585

    print(f"   Length after removals: {playlist.length()}")
    print(f"   Total duration after removals: {playlist.total_duration()} seconds")
    playlist.display_playlist()

    print(f"\n{ name }: ALL CHECKS PASSED")
    print() 


def main():
    print("#" * 68)
    print("                 MUSIC PLAYLIST ENGINE")
    print("#" * 68)

    run_playlist_demo(
        "SINGLY LINKED LIST",
        Singlelinkedlist(),
    )

    run_playlist_demo(
        "DOUBLY LINKED LIST",
        Doublylinkedlist(),
        supports_previous=True,
    )

    run_playlist_demo(
        "CIRCULAR SINGLY LINKED LIST",
        Circularsinglylinkedlist(),
        is_circular=True,
    )

    print("#" * 68)
    print("SUCCESS: ALL THREE PLAYLIST DEMONSTRATIONS PASSED")
    print("#" * 68)


if __name__ == "__main__":
    main()
