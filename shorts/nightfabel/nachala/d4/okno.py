"""Окно со своей сценой внутри кадра."""


class Layer:
    """Окно со своей сценой внутри кадра: место в долях кадра, форма и краски вещей, которые вылезают за край."""

    def __init__(s, r, box=(0, 0, 1, 1), clip=None, pop=(), S=1024, line=0.05, key=None):
        s.r, s.box, s.clip, s.pop, s.S, s.line, s.key = r, box, clip, pop, S, line, key
