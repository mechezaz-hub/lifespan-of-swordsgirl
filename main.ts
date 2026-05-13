light.showAnimation(light.rainbowAnimation, 5000)
game.splash("When The Lifespan Starts, The Swordsgirl Will Grow Up.")
game.splash("Remember, That Lifespan Won't Last For Long.")
game.splash("Good Luck!")
scene.setBackgroundColor(9)
let mySprite = sprites.create(assets.image`
    Swordsgirl
    `, SpriteKind.Player)
mySprite.lifespan = 1
mySprite.setFlag(SpriteFlag.ShowPhysics, true)
game.onUpdateInterval(5000, function on_update_interval() {
    mySprite.lifespan += 0.5
})
