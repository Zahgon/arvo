"""
Convenient helper functions for quickly manipulating and combining music21 elements.
"""

import numbers
from typing import Union, Sequence, Optional, Type
from music21 import duration
from music21 import note
from music21 import stream
from music21 import pitch
from music21 import chord

__all__ = [
    "convert_stream",
    "notes_to_stream",
    "durations_to_stream",
    "merge_streams",
    "append_stream"
]


def convert_stream(
    original_stream: stream.Stream,
    stream_class: Type[Union[stream.Voice, stream.Part, stream.Score]],
) -> stream.Stream:
    """Converts a stream to a the specified type

    Args:
        original_stream: The Stream to convert.
        stream_class: The type of stream to convert to (Score, Part or Voice).

    Returns:
        Converted stream.
    """
    pass


def notes_to_stream(
    pitches: Sequence[Union[numbers.Number, str, pitch.Pitch, note.Note, chord.Chord]]
) -> stream.Stream:
    """Creates a stream from a sequence of pitches.

    Args:
        pitches: Sequence of pitches to convert to a stream. Sequence can consist of pitch classes
          (0-11), midi note numbers (12+), note names (str), music21 Pitch objects, music21
          Note objects or music21 Chord objects.

    Returns:
        Stream containing a sequence of notes with the corresponding pitches.
    """
    pass


def durations_to_stream(
    durations: Sequence[Union[numbers.Number, duration.Duration, note.Note]]
):
    """Converts a sequence of durations to a Stream containing note objects of that duration.

    Args:
        durations: Sequence of durations to convert to a stream. Sequence can consist of numeric
          values (1 = quarter note), music21 Duration objects or music21 Note objects.

    Returns:
        Stream containing a sequence of notes with the corresponding durations.
    """
    pass


def merge_streams(
    *streams: stream.Stream,
    stream_class: Optional[Type[Union[stream.Voice, stream.Part, stream.Score]]] = None
) -> stream.Stream:
    """

    Creates a new stream by combining streams vertically.

    Args:
        *streams: Streams to merge.
        stream_class: Optional; The type of stream to convert to (Score, Part or Voice). By
        default, a generic Stream is returned.

    Returns:

    """
    pass


def append_stream(original_stream: stream.Stream, *streams: stream.Stream):
    """

    Appends all elements of one or more streams at the end of a stream.

    Args:
        original_stream: The stream to append to.
        *streams: Any number of streams to be appended to the original stream.
    """
    pass
