from dataclasses import dataclass
import angr
import claripy
from typing import Optional

@dataclass
class SolveResult:
    solution: bytes
    stdout: bytes
    found: bool

def solve(
    binary_path: str,
    use_stdin: bool,
    input_len: int,
    find_str: Optional[bytes] = None,
    avoid_str: Optional[bytes] = None,
    find_addr: Optional[int] = None,
    avoid_addr: Optional[int] = None,
) -> SolveResult:
    proj = angr.Project(binary_path, auto_load_libs=False)

    sym_input = claripy.BVS("sym_input", 8 * input_len)

    if use_stdin:
        state = proj.factory.full_init_state(stdin=sym_input)
    else:
        state = proj.factory.full_init_state(args=[binary_path, sym_input])

    simgr = proj.factory.simgr(state)

    find = None
    avoid = None

    if find_addr is not None:
        find = find_addr
    elif find_str is not None:
        def _find_str(s):
            out = s.posix.dumps(1)
            return find_str in out
        find = _find_str
    else:
        raise ValueError("Either find_str or find_addr must be provided")

    if avoid_addr is not None:
        avoid = avoid_addr
    elif avoid_str is not None:
        def _avoid_str(s):
            out = s.posix.dumps(1)
            return avoid_str in out
        avoid = _avoid_str

    if avoid is not None:
        simgr.explore(find=find, avoid=avoid)
    else:
        simgr.explore(find=find)

    if not simgr.found:
        return SolveResult(solution=b"", stdout=b"", found=False)

    found_state = simgr.found[0]
    solution = found_state.solver.eval(sym_input, cast_to=bytes)
    stdout = found_state.posix.dumps(1)
    return SolveResult(solution=solution, stdout=stdout, found=True)

