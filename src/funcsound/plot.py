"""Draw a sampled curve next to the notes derived from it."""

from .checks import _output_path, _require_curve, _require_parent, _require_path
from .types import Curve, Note


def plot_curve_with_notes(curve, notes, path=None):
    """Plot a curve and a piano-roll view of its notes.

    Parameters
    ----------
    curve : Curve
        Series drawn on the upper axes.
    notes : sequence of Note
        Notes drawn as horizontal lines on the lower axes.
    path : str or pathlib.Path or None, optional
        PNG path. A relative path is saved in ``examples/output``.
        When omitted, the figure is shown instead.

    Returns
    -------
    matplotlib.figure.Figure
        The created figure. It is closed when ``path`` is set.

    Raises
    ------
    TypeError
        If ``curve`` or an item of ``notes`` has the wrong type.
    ValueError
        If ``notes`` is empty or the path does not end in ``.png``.
    FileNotFoundError
        If a save path is given and its directory does not exist.

    Examples
    --------
    >>> import os, tempfile
    >>> from funcsound import curve_to_notes, sample_function
    >>> curve = sample_function('sin(x)', 0, 6.28, 200)
    >>> notes = curve_to_notes(curve, n_notes=8)
    >>> with tempfile.TemporaryDirectory() as folder:
    ...     target = os.path.join(folder, 'notes.png')
    ...     _ = plot_curve_with_notes(curve, notes, path=target)
    ...     exists = os.path.exists(target)
    >>> exists
    True
    """
    import matplotlib.pyplot as plt

    if not isinstance(curve, Curve):
        raise TypeError('curve must be a Curve')
    _require_curve(curve)
    if isinstance(notes, (str, bytes)) or not isinstance(notes, (list, tuple)):
        raise TypeError('notes must be a non-empty list or tuple of Note')
    if len(notes) == 0:
        raise ValueError('notes must not be empty')
    for note in notes:
        if not isinstance(note, Note):
            raise TypeError('notes must contain Note instances')
    if path is not None:
        path = str(_output_path(_require_path(path, 'path')))
        if not path.lower().endswith('.png'):
            raise ValueError('path must end with .png')
        _require_parent(path)
    fig, (ax_curve, ax_notes) = plt.subplots(2, 1, figsize=(9, 6))
    ax_curve.plot(curve.x, curve.y)
    ax_curve.set_title('Function graph')
    ax_curve.set_xlabel('x')
    ax_curve.set_ylabel('y')
    ax_curve.grid(True)
    for note in notes:
        ax_notes.hlines(note.pitch, note.start, note.start + note.duration, linewidth=6)
    ax_notes.set_title('Notes')
    ax_notes.set_xlabel('Time, s')
    ax_notes.set_ylabel('MIDI pitch')
    ax_notes.grid(True)
    fig.tight_layout()
    if path:
        fig.savefig(path)
        plt.close(fig)
    else:
        plt.show()
    return fig
