#!/usr/bin/env python3
"""CVSS v3.1 Base Score Calculator."""
import argparse, math

WEIGHTS = {
    "AV":  {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.20},
    "AC":  {"L": 0.77, "H": 0.44},
    "PR":  {
        "unchanged": {"N": 0.85, "L": 0.62, "H": 0.27},
        "changed":   {"N": 0.85, "L": 0.68, "H": 0.50},
    },
    "UI":  {"N": 0.85, "R": 0.62},
    "C":   {"H": 0.56, "L": 0.22, "N": 0.00},
    "I":   {"H": 0.56, "L": 0.22, "N": 0.00},
    "A":   {"H": 0.56, "L": 0.22, "N": 0.00},
}

SEVERITY = [(0, "NONE"), (0.1, "LOW"), (4.0, "MEDIUM"), (7.0, "HIGH"), (9.0, "CRITICAL")]

def roundup(x):
    return math.ceil(x * 10) / 10

def score(av, ac, pr, ui, s, c, i, a):
    s = s.upper(); av=av.upper(); ac=ac.upper(); pr=pr.upper()
    ui=ui.upper(); c=c.upper(); i=i.upper(); a=a.upper()
    scope_key = "changed" if s == "C" else "unchanged"
    isc = 1 - (1 - WEIGHTS["C"][c]) * (1 - WEIGHTS["I"][i]) * (1 - WEIGHTS["A"][a])
    if s == "U":
        iss = 6.42 * isc
    else:
        iss = 7.52 * (isc - 0.029) - 3.25 * (isc - 0.02) ** 15
    if iss <= 0:
        return 0.0
    exploitability = (8.22 * WEIGHTS["AV"][av] * WEIGHTS["AC"][ac]
                      * WEIGHTS["PR"][scope_key][pr] * WEIGHTS["UI"][ui])
    if s == "U":
        base = roundup(min(iss + exploitability, 10))
    else:
        base = roundup(min(1.08 * (iss + exploitability), 10))
    return base

def severity_label(s):
    label = "NONE"
    for threshold, name in SEVERITY:
        if s >= threshold:
            label = name
    return label

def vector_string(av, ac, pr, ui, s, c, i, a):
    return f"CVSS:3.1/AV:{av}/AC:{ac}/PR:{pr}/UI:{ui}/S:{s}/C:{c}/I:{i}/A:{a}"

PROMPTS = [
    ("AV", "Attack Vector", ["N=Network", "A=Adjacent", "L=Local", "P=Physical"]),
    ("AC", "Attack Complexity", ["L=Low", "H=High"]),
    ("PR", "Privileges Required", ["N=None", "L=Low", "H=High"]),
    ("UI", "User Interaction", ["N=None", "R=Required"]),
    ("S",  "Scope", ["U=Unchanged", "C=Changed"]),
    ("C",  "Confidentiality Impact", ["N=None", "L=Low", "H=High"]),
    ("I",  "Integrity Impact", ["N=None", "L=Low", "H=High"]),
    ("A",  "Availability Impact", ["N=None", "L=Low", "H=High"]),
]

def interactive():
    print("\n── CVSS v3.1 Base Score Calculator ──\n")
    vals = {}
    for key, label, options in PROMPTS:
        choices = "/".join(o.split("=")[0] for o in options)
        desc = "  ".join(options)
        while True:
            v = input(f"{label} [{choices}]\n  {desc}\n  → ").strip().upper()
            valid = [o.split("=")[0] for o in options]
            if v in valid:
                vals[key] = v
                break
            print(f"  Invalid. Choose from: {choices}")
        print()
    s = score(**{k.lower(): v for k, v in vals.items()})
    vec = vector_string(*[vals[k] for k in ["AV","AC","PR","UI","S","C","I","A"]])
    print(f"\n  Vector:   {vec}")
    print(f"  Score:    {s}")
    print(f"  Severity: {severity_label(s)}\n")

def main():
    p = argparse.ArgumentParser(description="CVSS v3.1 base score calculator")
    p.add_argument("--av", help="Attack Vector: N/A/L/P")
    p.add_argument("--ac", help="Attack Complexity: L/H")
    p.add_argument("--pr", help="Privileges Required: N/L/H")
    p.add_argument("--ui", help="User Interaction: N/R")
    p.add_argument("--s",  help="Scope: U/C")
    p.add_argument("--c",  help="Confidentiality: N/L/H")
    p.add_argument("--i",  help="Integrity: N/L/H")
    p.add_argument("--a",  help="Availability: N/L/H")
    args = p.parse_args()

    required = [args.av, args.ac, args.pr, args.ui, args.s, args.c, args.i, args.a]
    if all(required):
        s = score(args.av, args.ac, args.pr, args.ui, args.s, args.c, args.i, args.a)
        vec = vector_string(args.av.upper(), args.ac.upper(), args.pr.upper(),
                            args.ui.upper(), args.s.upper(), args.c.upper(),
                            args.i.upper(), args.a.upper())
        print(f"{vec} → {s} {severity_label(s)}")
    else:
        interactive()

if __name__ == "__main__":
    main()
