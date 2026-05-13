light.show_animation(light.rainbow_animation, 5000)
game.splash("When The Lifespan Starts, The Swordsgirl Will Grow Up.")
game.splash("Remember, That Lifespan Won't Last For Long.")
game.splash("Good Luck!")
scene.set_background_color(9)
mySprite = sprites.create(assets.image("""
    Swordsgirl
    """), SpriteKind.player)
mySprite.lifespan = 1
mySprite.set_flag(SpriteFlag.SHOW_PHYSICS, True)

def on_update_interval():
    mySprite.lifespan += 0.5
game.on_update_interval(5000, on_update_interval)
