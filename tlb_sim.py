#!/usr/bin/env python3
"""
TLB Simulator
Reads a Valgrind lackey memory trace (--tool=lackey --trace-mem=yes)
and simulates a set-associative TLB with LRU replacement.

Trace format:
  I  <addr>,<size>   instruction fetch
  L  <addr>,<size>   data load
  S  <addr>,<size>   data store
  M  <addr>,<size>   data modify (load + store, counts as 2 accesses)

Usage:
  python3 tlb_sim.py [options] <trace_file>

  -l <num_lines>      Number of lines (default: 64)
  -a <associativity>  Associativity (default: fully associative)
  -p <page_bits>      Page size (default: 4096)
  --itlb              Simulate separate I-TLB and D-TLB (default: unified)
"""

import sys
import argparse



def parse_trace_line(line):
    """
    Parse one line of a Valgrind lackey trace.
    Returns (access_type, address) or None if the line should be skipped.
    access_type is one of: 'I', 'L', 'S', 'M'
    """
    line = line.strip()
    if not line or line.startswith("=="):
        return None

    parts = line.split()
    if len(parts) != 2:
        return None

    access_type = parts[0]
    if access_type not in ("I", "L", "S", "M"):
        return None

    try:
        addr_str = parts[1].split(",")[0]
        address = int(addr_str, 16)
    except ValueError:
        return None

    return access_type, address

def main():
    parser = argparse.ArgumentParser(
        description="Simulate a TLB using a Valgrind lackey memory trace."
    )
    parser.add_argument("-e", "--entries", type=int, default=64,
                        help="Number of TLB entries (default: 64)")
    parser.add_argument("-a", "--assoc", type=int, default=-1,
                        help="Associativity (default: fully associative)")
    parser.add_argument("-p", "--page-size", type=int, default=4096,
                        help="Page size (default: 4096)")
    parser.add_argument("--split", action="store_true",
                        help="Simulate separate I-TLB and D-TLB")
    parser.add_argument("--ignore-instr", action="store_true",
                        help="Ignore instruction fetch accesses")


    args = parser.parse_args()

    # Validate that number of entries is a power of 2
    if args.entries <= 0 or (args.entries & (args.entries - 1)) != 0:
        print(f"Error: number of entries must be a power of 2, got {args.entries}")
        sys.exit(1)

    # Validate that the page size is a power of 2
    if args.page_size <= 0 or (args.page_size & (args.page_size - 1)) != 0:
        print(f"Error: page_size must be a power of 2, got {args.page_size}")
        sys.exit(1)

    # Validate that associativity divides number of entries
    if args.entries % args.assoc != 0:
        print(f"The associativity {args.associativity} must evenly divide the number of entries #{args.entries}")
        sys.exit(1)

    page_bits = args.page_size.bit_length() -1


    if args.assoc <= 0:
        args.assoc = args.entries

    # run the simulation

if __name__ == "__main__":
    main()