package main

import "core:fmt"
import "core:time"

fib :: proc(n: int, memo: []int) -> int {
	if n < 2 {
		return n
	}

	return fib(n - 1, memo) + fib(n - 2, memo)
}

main :: proc() {
	N :: 20
	memo := [N]int{}

	for i in 0..<N {
		start := time.tick_now()
		fi := fib(i, memo[:])
		elapsed := time.tick_since(start)
		
		fmt.printf("fib(%2d) = %5d (%d)\n", i, fi, elapsed) }
}