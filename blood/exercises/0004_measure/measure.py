"""Time one edit in the same generated program, in Blood and in Rust.

Usage: python3 measure.py [FUNCTIONS] [ROUNDS]      (defaults: 4000 functions, 5 rounds)

It writes both projects to a new temporary folder inside the current folder, then for each
tool: runs it once cold, changes one function's body, and times the next run. Every round
makes a different edit. It prints the median. Standard library only.
"""
import pathlib
import shutil
import statistics
import subprocess
import sys
import tempfile
import time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
ROUNDS = int(sys.argv[2]) if len(sys.argv) > 2 else 5
PER_FILE = 200


def blood_fn(i, k):
    call = f"step_{i - 1}(x)" if i % PER_FILE else "x"
    return (f"pub fn step_{i}(x: u64) -> u64 {{\n"
            f"    let y: u64 = {call} % 1000003 + {k}\n"
            f"    if y % 2 == 0 {{ y / 2 }} else {{ y * 3 + 1 }}\n}}\n")


def rust_fn(i, k):
    call = f"step_{i - 1}(x)" if i % PER_FILE else "x"
    return (f"pub fn step_{i}(x: u64) -> u64 {{\n"
            f"    let y: u64 = {call} % 1000003 + {k};\n"
            f"    if y % 2 == 0 {{ y / 2 }} else {{ y * 3 + 1 }}\n}}\n")


def write_all(root):
    b, r = root / "blood", root / "rust"
    b.mkdir()
    (r / "src").mkdir(parents=True)
    files = range(0, N, PER_FILE)
    (b / "package.blood").write_text(
        'Package {\n    name: "gen"\n    version: "0.1.0"\n    entry: "gen.main"\n}\n')
    (r / "Cargo.toml").write_text('[package]\nname = "gen"\nversion = "0.1.0"\nedition = "2021"\n')
    tops = [min(s + PER_FILE, N) - 1 for s in files]
    calls = "\n".join(f"    t = (t + m{t // PER_FILE}.step_{t}(t)) % 1000003" for t in tops)
    (b / "main.blood").write_text(
        "namespace gen\npub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {\n"
        f"    let t: u64 = 1\n{calls}\n" '    std.sys.Stdio.write_out("$t\\n")?\n}\n')
    mods = "".join(f"mod m{s // PER_FILE};\n" for s in files)
    rcalls = "\n".join(f"    t = (t + m{t // PER_FILE}::step_{t}(t)) % 1000003;" for t in tops)
    (r / "src/main.rs").write_text(
        f'{mods}fn main() {{\n    let mut t: u64 = 1;\n{rcalls}\n    println!("{{t}}");\n}}\n')
    for s in files:
        write_module(root, s, 1)
    return b, r


def write_module(root, start, k):
    ids = range(start, min(start + PER_FILE, N))
    m = start // PER_FILE
    # Only the first function in the module changes when k changes.
    ks = [k] + [1] * (len(ids) - 1)
    (root / f"blood/m{m}.blood").write_text(
        f"namespace gen.m{m}\n" + "".join(map(blood_fn, ids, ks)))
    (root / f"rust/src/m{m}.rs").write_text("".join(map(rust_fn, ids, ks)))


def timed(cmd, cwd):
    t = time.perf_counter()
    done = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    took = time.perf_counter() - t
    if done.returncode:
        sys.exit(f"{' '.join(cmd)} failed:\n{done.stdout}{done.stderr}")
    return took


def main():
    for tool in ("blood", "cargo"):
        if not shutil.which(tool):
            sys.exit(f"{tool} is not on your PATH")
    with tempfile.TemporaryDirectory(dir=".") as tmp:
        root = pathlib.Path(tmp).resolve()
        b, r = write_all(root)
        jobs = {
            "blood check": (["blood", "check"], b),
            "cargo check": (["cargo", "check", "--offline"], r),
            "blood build --dev": (["blood", "build", "--dev", "-o", "out"], b),
            "cargo build": (["cargo", "build", "--offline"], r),
        }
        cold = {name: timed(*job) for name, job in jobs.items()}
        same = [subprocess.run([p], capture_output=True, text=True).stdout
                for p in (b / "out", r / "target/debug/gen")]
        if same[0] != same[1]:
            sys.exit(f"the two programs disagree: {same}")
        edits = {name: [] for name in jobs}
        k = 1
        for _ in range(ROUNDS):
            for name, job in jobs.items():
                k += 1
                write_module(root, 0, k)
                edits[name].append(timed(*job))
        print(f"{N} functions, {ROUNDS} edits each, seconds")
        print(f"{'':20}{'first run':>10}{'after one edit':>16}")
        for name in jobs:
            print(f"{name:20}{cold[name]:>10.2f}{statistics.median(edits[name]):>16.2f}")


main()
