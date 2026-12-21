class_name Player
extends CharacterBody2D
# Enemy.hit() in a comment must not count
const Bullet = preload("res://weapons/bullet.gd")
const SPEED = 200.0

func _physics_process(delta):
	move_and_slide()

func shoot():
	var b = Bullet.new()
	b.fire(global_position)
	Game.add_score(1)
	print("Enemy.hit() in a string must not count, nor #this")

func _on_hurtbox_entered(area):
	pass
