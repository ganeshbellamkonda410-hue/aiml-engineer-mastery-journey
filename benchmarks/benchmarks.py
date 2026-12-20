import numpy as np
import time 
SIZE=1_000_000

def python_operation(a,b):
    result=[]
    for x, y in zip(a,b):
        result.append(x*y+x)
    return result
def numpy_operation(a, b):
    return a * b + a
def benchmark():
    a_list = list(range(SIZE))
    b_list = list(range(SIZE))

    a_array = np.arange(SIZE, dtype=np.float64)
    b_array = np.arange(SIZE, dtype=np.float64)

    # Python benchmark
    start = time.perf_counter()

    python_result = python_operation(
        a_list, b_list
    )

    python_time = time.perf_counter() - start

    # NumPy benchmark
    start = time.perf_counter()

    numpy_result = numpy_operation(
        a_array, b_array
    )

    numpy_time = time.perf_counter() - start

    # Validate correctness
    assert np.allclose(
        python_result, numpy_result
    )

    # Calculate speedup
    speedup = python_time / numpy_time

    print("\nBENCHMARK RESULTS")
    print("-------------------------")

    print(f"Python time: {python_time:.6f} seconds")
    print(f"NumPy time:  {numpy_time:.6f} seconds")
    print(f"Speedup:     {speedup:.2f}x")

if __name__ == "__main__":
    benchmark()