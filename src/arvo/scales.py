"""
Module that extends music 21 scales system.
"""

__all__ = ["AbstractPentatonicScale", "PentatonicScale"]

import music21
from music21.scale import intervalNetwork


class AbstractPentatonicScale(music21.scale.AbstractScale):
    def __init__(self, mode=None):
        super().__init__()
        self.type = "Abstract Pentatonic"
        # all pentatonic scales are octave duplicating
        self.octaveDuplicating = True
        # here, accept None
        self.buildNetwork(mode=mode)

    def buildNetwork(self, mode=None):
        pass
        # might also set weights for tonic and dominant here


class PentatonicScale(music21.scale.ConcreteScale):
    usePitchDegreeCache = True

    def __init__(self, tonic=None, mode=None):
        super().__init__(tonic=tonic)
        self._abstract = AbstractPentatonicScale(mode=mode)
        self.type = "Pentatonic"
