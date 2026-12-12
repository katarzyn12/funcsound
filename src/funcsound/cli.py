import argparse
from .sampling import sample_function
from .waveform import curve_to_waveform
from .pitch import curve_to_pitch_sweep
from .wav_io import write_wav
from .notes import curve_to_notes
from .midi_io import write_midi


def main(argv=None):
    p = argparse.ArgumentParser(prog="funcsound")
    p.add_argument("expr", help="формула, наприклад 'sin(x)'")
    p.add_argument("--range", nargs=2, type=float, default=[0, 6.2832],
                   metavar=("XMIN", "XMAX"))
    p.add_argument("--mode", choices=["wave", "sweep", "melody"],
                   default="wave")
    p.add_argument("--scale", default="major")
    p.add_argument("--out", required=True)
    args = p.parse_args(argv)

    curve = sample_function(args.expr, args.range[0], args.range[1])
    if args.mode == "wave":
        write_wav(args.out, curve_to_waveform(curve))
    elif args.mode == "sweep":
        write_wav(args.out, curve_to_pitch_sweep(curve))
    else:
        write_midi(args.out, curve_to_notes(curve, scale=args.scale))
    print(f"Збережено: {args.out}")


if __name__ == "__main__":
    main()