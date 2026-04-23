"""
Module for transformations such as transposition and inversion.
"""
import copy
from typing import Union

from music21 import pitch
from music21 import scale
from music21 import stream

__all__ = ["scalar_transposition", "scalar_inversion", "octave_shift"]


def scalar_transposition(
    original_stream: stream.Stream,
    steps: int,
    reference_scale: scale.ConcreteScale = scale.ChromaticScale("C"),
    in_place: bool = False,
) -> stream.Stream:
    """Performs scale-space transpotition on a stream.

    Transposes all notes in a stream by a specified amount of scale steps in a specific scale space.

    Args:
        original_stream: The stream to process.
        steps: The amount of steps to transpose. Positive values transpose up, negative values
          transpose down.
        reference_scale: Optional; The scale to use as reference. By default, the chromatic scale
          is used.
        in_place: Optional; If true, the operation is done in place on the original stream. By
          default, a new Stream object is returned.

    Returns:
        The transposed stream.
    """
    pass


def scalar_inversion(
    original_stream: stream.Stream,
    inversion_axis: Union[str, pitch.Pitch],
    reference_scale: scale.ConcreteScale = scale.ChromaticScale("C"),
    in_place: bool = False,
) -> stream.Stream:
    """Performs a scale-space inversion on a stream.

    Args:
        original_stream: The stream to process.
        inversion_axis: The pitch around which to execute the inversion.
        reference_scale: Optional; The scale to use as reference. By default, the chromatic scale is
          used.
        in_place: Optional; If true, the operation is done in place on the original stream. By
          default, a new Stream object is returned.

    Returns:
        The inverted stream.
    """
    pass


def retrograde(
    original_stream: stream.Stream,
    in_place: bool = False,
) -> stream.Stream:
    """Performs a retrograde operation on a Stream.

    Args:
        original_stream: The Stream to process.
        in_place: Optional; If true, the operation is done in place on the original stream. By
          default, a new Stream object is returned.

    Returns:
        The reversed Stream.
    """
    pass


def octave_shift(original_stream: stream.Stream, octave_interval, in_place=False):
    """Transpooses a Stream up or down by a number of octaves

    Args:
        original_stream: Stream to process.
        octave_interval: The octave shift. Postive numbers transpose up, negative numbers transpose
          down.
        in_place: Optional; If true, the operation is done in place on the original stream. By
          default, a new Stream object is returned.

    Returns:
        The transposed Stream.
    """
    pass


def _transpose_pitch_in_scale_space(
    original_pitch: pitch.Pitch,
    steps: int,
    reference_scale: scale.ConcreteScale,
) -> pitch.Pitch:
    pass


def _get_scale_distance(pitch_a, pitch_b, reference_scale):
    pass
