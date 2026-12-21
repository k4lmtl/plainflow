class_name Enemy
extends Player

func hit():
	Game.reset()
	var speed = Player.SPEED
	Fancy.sparkle()
