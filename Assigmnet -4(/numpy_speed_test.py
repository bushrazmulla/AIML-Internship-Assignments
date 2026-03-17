# ============================================================
#  Assignment  : NumPy Speed Test
#  Description : Compare Python lists vs NumPy arrays with
#                1 million numbers, measure execution time,
#                and document 3 observations
# ============================================================

import time
import numpy as np

SIZE = 1_000_000   # 1 million numbers


# ── Helpers ──────────────────────────────────────────────────

def banner(text):
    line = "=" * 58
    print(line)
    print(f"  {text}")
    print(line)

def section(text):
    print(f"\n  ── {text} {'─' * (48 - len(text))}")

def speedup(list_time, numpy_time):
    return list_time / numpy_time


# ── Test 1 : Creation ────────────────────────────────────────

def test_creation():
    # Python list
    t0 = time.perf_counter()
    py_list = list(range(SIZE))
    t1 = time.perf_counter()
    list_time = t1 - t0

    # NumPy array
    t0 = time.perf_counter()
    np_array = np.arange(SIZE)
    t1 = time.perf_counter()
    numpy_time = t1 - t0

    return list_time, numpy_time, py_list, np_array


# ── Test 2 : Element-wise addition (add 5 to every element) ──

def test_addition(py_list, np_array):
    # Python list
    t0 = time.perf_counter()
    result_list = [x + 5 for x in py_list]
    t1 = time.perf_counter()
    list_time = t1 - t0

    # NumPy array
    t0 = time.perf_counter()
    result_array = np_array + 5
    t1 = time.perf_counter()
    numpy_time = t1 - t0

    return list_time, numpy_time


# ── Test 3 : Sum of all elements ─────────────────────────────

def test_sum(py_list, np_array):
    # Python list
    t0 = time.perf_counter()
    total_list = sum(py_list)
    t1 = time.perf_counter()
    list_time = t1 - t0

    # NumPy array
    t0 = time.perf_counter()
    total_array = np_array.sum()
    t1 = time.perf_counter()
    numpy_time = t1 - t0

    return list_time, numpy_time


# ── Test 4 : Element-wise multiplication (multiply by 3) ─────

def test_multiplication(py_list, np_array):
    # Python list
    t0 = time.perf_counter()
    result_list = [x * 3 for x in py_list]
    t1 = time.perf_counter()
    list_time = t1 - t0

    # NumPy array
    t0 = time.perf_counter()
    result_array = np_array * 3
    t1 = time.perf_counter()
    numpy_time = t1 - t0

    return list_time, numpy_time


# ── Test 5 : Mean calculation ────────────────────────────────

def test_mean(py_list, np_array):
    # Python list
    t0 = time.perf_counter()
    mean_list = sum(py_list) / len(py_list)
    t1 = time.perf_counter()
    list_time = t1 - t0

    # NumPy array
    t0 = time.perf_counter()
    mean_array = np_array.mean()
    t1 = time.perf_counter()
    numpy_time = t1 - t0

    return list_time, numpy_time


# ── Memory Usage ─────────────────────────────────────────────

def memory_usage(py_list, np_array):
    import sys
    list_mem  = sys.getsizeof(py_list) + sum(sys.getsizeof(i) for i in py_list[:100]) * (SIZE // 100)
    array_mem = np_array.nbytes
    return list_mem, array_mem


# ── Main ─────────────────────────────────────────────────────

def main():
    banner("NumPy Speed Test  —  1,000,000 Numbers")
    print(f"\n  NumPy version : {np.__version__}")
    print(f"  Dataset size  : {SIZE:,} integers (0 to {SIZE-1})")

    # ── Run all tests ────────────────────────────────────────
    section("Running tests, please wait...")

    c_list,  c_np,  py_list, np_array = test_creation()
    a_list,  a_np                     = test_addition(py_list, np_array)
    s_list,  s_np                     = test_sum(py_list, np_array)
    m_list,  m_np                     = test_multiplication(py_list, np_array)
    mn_list, mn_np                    = test_mean(py_list, np_array)
    lmem,    nmem                     = memory_usage(py_list, np_array)

    # ── Results table ────────────────────────────────────────
    print()
    banner("Results Table  📊")

    header = f"\n  {'Operation':<26} {'Python List':>14} {'NumPy Array':>14} {'Speedup':>10}"
    divider = f"  {'-'*26} {'-'*14} {'-'*14} {'-'*10}"
    print(header)
    print(divider)

    rows = [
        ("Creation",           c_list,  c_np),
        ("Element-wise Add +5",a_list,  a_np),
        ("Sum of all elements",s_list,  s_np),
        ("Multiply ×3",        m_list,  m_np),
        ("Mean calculation",   mn_list, mn_np),
    ]

    for label, lt, nt in rows:
        sp = speedup(lt, nt)
        print(f"  {label:<26} {lt*1000:>12.3f}ms {nt*1000:>12.3f}ms {sp:>9.1f}x")

    # ── Memory comparison ────────────────────────────────────
    print()
    banner("Memory Usage  💾")
    print(f"\n  Python List  : ~{lmem / 1_000_000:.1f} MB")
    print(f"  NumPy Array  :  {nmem / 1_000_000:.1f} MB")
    print(f"  NumPy saves  :  ~{(lmem - nmem) / 1_000_000:.1f} MB  "
          f"({(1 - nmem/lmem)*100:.0f}% less memory)")

    # ── 3 Observations ──────────────────────────────────────
    print()
    banner("3 Observations  🔍")

    avg_speedup = sum(speedup(lt, nt) for _, lt, nt in rows) / len(rows)
    best_op     = max(rows, key=lambda r: speedup(r[1], r[2]))

    print(f"""
  Observation 1 — NumPy is dramatically faster for numeric operations
  ─────────────────────────────────────────────────────────────────────
  Across all 5 tests, NumPy arrays were on average {avg_speedup:.0f}x faster than
  Python lists. The biggest gap appeared in "{best_op[0]}"
  ({speedup(best_op[1], best_op[2]):.1f}x faster). This is because NumPy operations
  are implemented in C under the hood, avoiding Python's interpreter
  overhead on every element.

  Observation 2 — Vectorization eliminates the need for loops
  ─────────────────────────────────────────────────────────────────────
  With Python lists, adding 5 to 1 million elements requires a for-loop
  that calls Python's addition operator 1,000,000 times. NumPy's
  vectorized syntax (array + 5) applies the operation in a single C-level
  batch — making the code both faster AND shorter to write.

  Observation 3 — NumPy uses far less memory
  ─────────────────────────────────────────────────────────────────────
  Python lists store each integer as a full Python object (~28 bytes each),
  totalling ~{lmem/1e6:.0f} MB for 1 million numbers. NumPy stores the same
  data as raw int64 values (8 bytes each) = {nmem/1e6:.0f} MB — roughly
  {lmem//nmem}x more memory-efficient. For large datasets, this difference
  is critical for performance and scalability.
""")

    banner("Conclusion  ✅")
    print("""
  For any task involving large numeric datasets — scientific computing,
  data analysis, machine learning — NumPy arrays are the clear choice
  over Python lists due to superior speed, memory efficiency, and the
  convenience of vectorized mathematical operations.
""")


if __name__ == "__main__":
    main()
