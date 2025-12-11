import argparse
import os
import subprocess
from .core import solve

def cmd_solve(args):
    if not os.path.exists(args.binary):
        print(f"[-] Binary not found: {args.binary}")
        return

    if args.find_str and args.find_addr:
        print("[-] Please specify only one of --find-str or --find-addr")
        return

    find_addr = int(args.find_addr, 0) if args.find_addr else None
    avoid_addr = int(args.avoid_addr, 0) if args.avoid_addr else None

    res = solve(
        binary_path=args.binary,
        use_stdin=args.stdin,
        input_len=args.input_len,
        find_str=args.find_str.encode() if args.find_str else None,
        avoid_str=args.avoid_str.encode() if args.avoid_str else None,
        find_addr=find_addr,
        avoid_addr=avoid_addr,
    )

    if not res.found:
        print("[-] No solution found")
        return

    print("[+] Solution bytes:", repr(res.solution))
    print("[+] Length:", len(res.solution))
    print("[+] As text:", res.solution.decode("latin-1", errors="ignore"))
    print("\n[+] angr simulated stdout:")
    print(res.stdout.decode("utf-8", errors="ignore"))

    if not args.no_run:
        print("\n[+] Running real binary with same input...")
        proc = subprocess.run(
            [args.binary],
            input=res.solution,
            capture_output=True,
        )
        print(proc.stdout.decode("utf-8", errors="ignore"))

def build_parser():
    p = argparse.ArgumentParser(prog="ez-angr", description="Angr helper for binary solving")
    sub = p.add_subparsers(dest="command", required=True)

    solve_p = sub.add_parser("solve", help="Solve for an input that triggers success")
    solve_p.add_argument("binary", help="Path to binary")
    solve_p.add_argument("--stdin", action="store_true", help="Use stdin (default)", default=True)
    solve_p.add_argument("--argv", dest="stdin", action="store_false", help="Use argv[1]")
    solve_p.add_argument("--input-len", type=int, default=32, help="Length of symbolic input")

    solve_p.add_argument("--find-str", help="Substring in stdout indicating success")
    solve_p.add_argument("--find-addr", help="Address (hex or dec) indicating success")

    solve_p.add_argument("--avoid-str", help="Substring in stdout to avoid")
    solve_p.add_argument("--avoid-addr", help="Address (hex or dec) to avoid")

    solve_p.add_argument("--no-run", action="store_true", help="Do not re-run the real binary")

    solve_p.set_defaults(func=cmd_solve)

    return p

def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)

