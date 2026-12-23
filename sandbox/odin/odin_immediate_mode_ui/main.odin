package main

import "core:fmt"
import rl "vendor:raylib"

is_hovered :: proc(mouse: rl.Vector2, rect: rl.Rectangle) -> bool {
	return(
		mouse.x >= rect.x &&
		mouse.x < rect.x + rect.width &&
		mouse.y >= rect.y &&
		mouse.y < rect.y + rect.height \
	)
}

button :: proc(rect: rl.Rectangle) -> bool {
	mouse := rl.GetMousePosition()

	hovered := is_hovered(mouse, rect)
	clicked := hovered && rl.IsMouseButtonPressed(.LEFT)
	
	color :=  hovered ? rl.SKYBLUE : rl.BLUE

	rl.DrawRectangleRec(rect, color)
	return clicked
}

main :: proc() {
	rl.InitWindow(800, 600, "Immediate Mode UI")
	defer rl.CloseWindow()

	rl.SetTargetFPS(60)

	counter := 0
	
	for !rl.WindowShouldClose() {
		rl.BeginDrawing()
		
		rl.ClearBackground(rl.DARKGRAY)

		if button(rl.Rectangle{100, 100, 200, 60}) {
			counter += 1
			fmt.println(counter)
		}
		
		if button(rl.Rectangle{100, 180, 200, 60}) {
			counter -= 1
			fmt.println(counter)
		}

		rl.EndDrawing()
	}
}
