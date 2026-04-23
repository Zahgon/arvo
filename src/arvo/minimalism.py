"""
Module for generative mathematical processes, such addition or subtraction.
"""

import math
import copy
import enum
from typing import Optional, Union, Sequence

from music21 import stream

from arvo import sequences
from arvo import tools


__all__ = [
    "Direction",
    "StepMode",
    "additive_process",
    "subtractive_process",
    "scanning_process",
]


class Direction(enum.Enum):
    """
    Determines the direction of minimalism processes.

    FORWARD starts the process from the beginning of the stream;
    BACKWARD starts the process from the end of the stream;
    INWARD starts the process from the extremities of the stream inward;
    OUTWARD starts the process from the middle of the stream outward.
    """

    FORWARD = 1
    BACKWARD = 2
    INWARD = 3
    OUTWARD = 4


class StepMode(enum.Enum):
    """
    Determines the step mode for minimalism processes.

    In RELATIVE mode, step determines the amount of elements added each iteration relative to the
      previous iteration.
    In ABSOLUTE mode, step determines the amount of elements added each iteration relative to
      the starting point.
    """
    RELATIVE = 1
    ABSOLUTE = 2


def additive_process(
    original_stream: stream.Stream,
    direction: Direction = Direction.FORWARD,
    step_value: Union[int, Sequence[int]] = 1,
    step_mode: StepMode = StepMode.RELATIVE,
    repetitions: Union[int, Sequence[int]] = 1,
    iterations_start: Optional[int] = None,
    iterations_end: Optional[int] = None,
) -> stream.Stream:
    """Applies an additive process to a stream.

    Builds a new stream by applying an additive process to the original stream. Only note and
    chord objects are included.

    Args:
        original_stream: The original stream to process.
        direction: Optional; Determines the direction of the additive process. Default is FORWARD.
        step_value: Optional; Determines the number of elements added each iteration. Default is
          1. If provided a sequence of numbers (for example, sequences.PRIMES), the step parameter
          will cycle through the sequence each iteration, looping if it reaches the end of the
          sequence.
        step_mode: Optional; Determines the step mode. In RELATIVE mode, step determines the
          amount of elements added each iteration relative to the previous iteration. In
          ABSOLUTE mode, step determines the amount of elements added each iteration relative
          to the starting point.
        repetitions: Optional; Determines the number of times each segment is repeated before
          moving to the next iteration. Default is 1. If provided a sequence of numbers (for
          example, sequences.PRIMES), the repetitions parameter will cycle through the sequence
          each iteration, looping if it reaches the end of the sequence.
        iterations_start: Optional; Starts the process at the specified iteration. By default,
          additive processes start at iteration 1.
        iterations_end: Optional; Stops the process at the specified iteration. By default, the
          process runs until the original stream is completed or an infinite loop is detected.
    Returns:
        The new stream created by the additive process.
    """
    pass


def subtractive_process(
    original_stream: stream.Stream,
    direction: Direction = Direction.FORWARD,
    step_value: Union[int, Sequence[int]] = 1,
    step_mode: StepMode = StepMode.RELATIVE,
    repetitions: Union[int, Sequence[int]] = 1,
    iterations_start: Optional[int] = None,
    iterations_end: Optional[int] = None,
) -> stream.Stream:
    """Applies an subtractive process to a stream.

    Builds a new stream by applying a subtractive process to the original stream. Only note and
    chord objects are included.

    Args:
        stream: The original stream to process.
        direction: Optional; The direction of the subtractive process. Default is Direction.FORWARD.
        step_value: Optional; Determines the number of elements subtracted each iteration. Default
         is 1. If provided a sequence of numbers (for example, sequences.PRIMES), the step
         parameter will cycle through the sequence each iteration, looping if it reaches the
         end of the sequence.
        step_mode: Optional; Determines the step mode. In RELATIVE mode, step determines the amount
          of elements subtracted each iteration relative to the previous iteration. In ABSOLUTE
          mode, step determines the amount of elements subtracted each iteration relative to the
          starting point.
        repetitions: Optional; Determines the number of times each segment is repeated before moving
          to the next iteration. Default is 1. If provided a sequence of numbers (for example,
          sequences.PRIMES), the repetitions parameter will cycle through the sequence each
          iteration, looping if it reaches the end of the sequence.
        iterations_start: Optional; Starts the process at the specified iteration. By default
          subtractive processes start at iteration 0.
        iterations_end: Optional; Determines the number of iterations to do before the process
          stops. By default, the process runs until the original stream disappears. Note that the
          subtractive process starts with the complete stream, so the first iteration results in
          the second segment.

    Returns:
        The new stream created by the subtractive process.

    """
    pass


# !! scanning_process is in a development state !!
def scanning_process(
    original_stream: stream.Stream,
    direction: Direction = Direction.FORWARD,
    step_value: Union[int, Sequence[int]] = 1,
    step_mode: StepMode = StepMode.RELATIVE,
    window_size: Union[int, Sequence[int]] = 2,
    repetitions: Union[int, Sequence[int]] = 1,
    iterations_start: Optional[int] = None,
    iterations_end: Optional[int] = None,
) -> stream.Stream:
    """Applies a scanning process to a stream.

    Builds a new stream by applying an scanning process to the original stream. Only note and
    chord objects are included. Provided a stream of 6 elements, with a LINEAR sequence in FORWARD
    direction, with a window_size of 2, this function will return a stream composed of:
    12|23|34|45|56|6. With a PRIMES sequence, the result would be 12|34|6 (sequence = [0, 2, 3,
    5, 7...]).
    TODO: include inward/outward directions, repetitions and iterations options
    TODO: include list[int] option for window_size

    Args:
        original_stream: The original stream to process.
        direction: Optional; The direction of the scanning process. Default is Direction.FORWARD.
        sequence: Optional; Determines the number sequence governing the starting position of the
          window for each step of the scanning process.
          Default is sequences.LINEAR ([1,2,3,4,5,6,7...]).
        window_size: Options; Determines the size of the "window" that is scanning the original
          stream.
        repetitions: Optional; Determines the number of times each segment is repeated before
          moving to the next step in the sequence. Default is 1.
        steps: Optional; Stops the additive process after n steps in the sequence. By default,
          it runs until the original stream is completed.
        iterations_start: Optional; Starts the process at the specified iteration. By default,
          scanning processes start at iteration 1.
        iterations_end: Optional; Stops the process at the specified iteration. By default, the
          process runs until the original stream is entierly traversed.


    Returns:
        The new stream created by the subtractive process.
    """
    pass
