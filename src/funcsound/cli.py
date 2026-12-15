"""Command-line entry point for the three sonification modes."""

import argparse

from .midi_io import write_midi
from .notes import curve_to_notes
from .pitch import curve_to_pitch_sweep
from .sampling import sample_function
from .wav_io import write_wav
from .waveform import curve_to_waveform


def main(argv=None):
    """Parse arguments and write a WAV or MIDI file.

    Parameters
    ----------
    argv : sequence of str or None, optional
        Arguments without the program name. ``None`` reads the process
        arguments.

    Returns
    -------
    None

    Raises
    ------
    SystemExit
        If arguments are missing or an input is rejected.

    Examples
    --------
    >>> import os, tempfile
    >>> with tempfile.TemporaryDirectory() as folder:  # doctest: +ELLIPSIS
    ...     target = os.path.join(folder, 'song.mid')
    ...     main(['sin(x)', '--range', '0', '6.28', '--mode', 'melody',
    ...           '--scale', 'minor', '--out', target])
    ...     exists = os.path.exists(target)
    Saved: ...song.mid
    >>> exists
    True

    The same call from a shell is ``funcsound "sin(x)" --range 0 6.28
    --mode melody --scale minor --out song.mid``.
    """
    parser = argparse.ArgumentParser(
        prog='funcsound',
        description='Sonify a formula in the variable x.',
    )
    parser.add_argument('expr', help="expression in x, for example sin(x)")
    parser.add_argument(
        '--range',
        nargs=2,
        type=float,
        default=[0.0, 6.2832],
        metavar=('XMIN', 'XMAX'),
        help='sampling interval',
    )
    parser.add_argument(
        '--mode',
        choices=['wave', 'sweep', 'melody'],
        default='wave',
        help='wave uses the graph as a timbre, sweep uses it as pitch, melody writes MIDI',
    )
    parser.add_argument(
        '--scale',
        default='major',
        help='scale used by melody mode: major, minor, pentatonic, or chromatic',
    )
    parser.add_argument('--out', required=True, help='output .wav or .mid path')
    args = parser.parse_args(argv)
    try:
        if args.mode == 'melody' and not str(args.out).lower().endswith('.mid'):
            raise ValueError('melody mode requires a .mid output path')
        if args.mode in ('wave', 'sweep') and not str(args.out).lower().endswith('.wav'):
            raise ValueError('wave and sweep modes require a .wav output path')
        curve = sample_function(args.expr, args.range[0], args.range[1])
        if args.mode == 'wave':
            saved = write_wav(args.out, curve_to_waveform(curve))
        elif args.mode == 'sweep':
            saved = write_wav(args.out, curve_to_pitch_sweep(curve))
        else:
            saved = write_midi(args.out, curve_to_notes(curve, scale=args.scale))
    except (TypeError, ValueError, FileNotFoundError) as exc:
        parser.error(str(exc))
    print(f'Saved: {saved}')


if __name__ == '__main__':
    main()
