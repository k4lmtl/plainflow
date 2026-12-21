extends Node
signal score_changed(value)
var score := 0

func add_score(points: int) -> void:
	score += points
	score_changed.emit(score)

func reset():
	score = 0
