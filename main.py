# dogs
gamejam.register("crossroad", _crossroad.main9)
gamejam.register("avoid", _dogdodge.main)
gamejam.register("catch", _catchdog.main13)
gamejam.register("pet", _petdog.main2)
# underwater
gamejam.register("conch", _conch.main8)
gamejam.register("guppy", _guppy.main14)
# race
gamejam.register("duckrace", _duckrace.main19)
gamejam.register("sunrun", _sunrun.main21)
gamejam.register("race", _race.main18)
# survive
gamejam.register("dac", _dac.main11)
gamejam.register("survival", _survival.main22)
gamejam.register("dodge", _dodge.main12)
# party
gamejam.register("balloon", _balloon.main3)
gamejam.register("juggle", _juggle.main15)
gamejam.register("balloondart", _balloondart.main4)
# date
gamejam.register("brush", _brush.main5)
gamejam.register("date", _date.main10)
# ?
gamejam.register("spell", _spell.main20)
# forest
gamejam.register("chop", _chop.main6)
gamejam.register("chop2", _chop2.main7)
gamejam.register("tap", _tap.main23)
gamejam.register("mice", _mice.main17)
# maze
gamejam.register("maze", _maze.main16)
gamejam.init()
@namespace
class _dogdodge:
    def main():
        evil: Sprite = None
        hit = 0
        
        def on_on_overlap(sprite, otherSprite):
            nonlocal hit
            otherSprite.destroy()
            hit = 1
        sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap)
        
        scene.set_background_color(7)
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("AVOID", 500)
        goodBoi = sprites.create(img("""
                . . 4 4 4 . . . . 4 4 4 . . . .
                . 4 5 5 5 e . . e 5 5 5 4 . . .
                4 5 5 5 5 5 e e 5 5 5 5 5 4 . .
                4 5 5 4 4 5 5 5 5 4 4 5 5 4 . .
                e 5 4 4 5 5 5 5 5 5 4 4 5 e . .
                . e e 5 5 5 5 5 5 5 5 e e . . .
                . . e 5 f 5 5 5 5 f 5 e . . . .
                . . f 5 5 5 4 4 5 5 5 f . . f f
                . . f 4 5 5 f f 5 5 6 f . f 5 f
                . . . f 6 6 6 6 6 6 4 4 f 5 5 f
                . . . f 4 5 5 5 5 5 5 4 4 5 f .
                . . . f 5 5 5 5 5 4 5 5 f f . .
                . . . f 5 f f f 5 f f 5 f . . .
                . . . f f . . f f . . f f . . .
                """),
            SpriteKind.player)
        goodBoi.set_position(80, 120)
        controller.move_sprite(goodBoi)
        goodBoi.set_stay_in_screen(True)
        
        def on_update_interval():
            nonlocal evil
            evil = sprites.create(img("""
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f f f f . . . . . . . . . . . . . .
                    . . . . f f f 2 2 f f f . . . . . . . . . . . .
                    . . . f f f 2 2 2 2 f f f . . . . . . . . . . .
                    . . f f f e e e e e e f f f . . . . . . . . . .
                    . . f f e 2 2 2 2 2 2 e e f . . . . . . . . . .
                    . . f e 2 f f f f f f 2 e f . . . . . . . . . .
                    . . f f f f e e e e f f f f . . . . . . . . . .
                    . f f e f b f 4 4 f b f e f f . . . . . . . . .
                    . f e e 4 1 f d d f 1 4 e e f . . . . . . . . .
                    f d f e e d d d d d 4 e f f . . . . . . . . . .
                    f b f f e e 4 4 4 e d d 4 e . . . . . . . . . .
                    f b f 4 f 2 2 2 2 e d d e . . . . . . . . . . .
                    f c f . f 2 2 c c c e e . . . . . . . . . . . .
                    . f f . f 4 4 c d c 4 f . . . . . . . . . . . .
                    . . . . f f f d d c f f . . . . . . . . . . . .
                    . . . . . f d d c f f . . . . . . . . . . . . .
                    . . . . c d d c . . . . . . . . . . . . . . . .
                    . . . . c d c . . . . . . . . . . . . . . . . .
                    . . . . c c . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    """),
                SpriteKind.enemy)
            evil.set_position(randint(10, 150), 0)
            evil.set_velocity(0, randint(80, 130))
            evil.set_flag(SpriteFlag.DESTROY_ON_WALL, True)
        game.on_update_interval(300, on_update_interval)
        
        
        def on_on_update():
            if hit == 0:
                gamejam.win(True)
            else:
                gamejam.win(False)
        game.on_update(on_on_update)
        
@namespace
class SpriteKind2:
    Dog = SpriteKind.create()
    Tree = SpriteKind.create()
    Cloud = SpriteKind.create()
@namespace
class _petdog:
    def main2():
        cloud: Sprite = None
        tree: Sprite = None
        gameWon = False
        person: Sprite = None
        dog: Sprite = None
        def makeDog():
            nonlocal dog
            dog = sprites.create(img("""
                    . . 4 4 4 . . . . 4 4 4 . . . .
                    . 4 5 5 5 e . . e 5 5 5 4 . . .
                    4 5 5 5 5 5 e e 5 5 5 5 5 4 . .
                    4 5 5 4 4 5 5 5 5 4 4 5 5 4 . .
                    e 5 4 4 5 5 5 5 5 5 4 4 5 e . .
                    . e e 5 5 5 5 5 5 5 5 e e . . .
                    . . e 5 f 5 5 5 5 f 5 e . . . .
                    . . f 5 5 5 4 4 5 5 5 f . . f f
                    . . f 4 5 5 f f 5 5 6 f . f 5 f
                    . . . f 6 6 6 6 6 6 4 4 f 5 5 f
                    . . . f 4 5 5 5 5 5 5 4 4 5 f .
                    . . . f 5 5 5 5 5 4 5 5 f f . .
                    . . . f 5 f f f 5 f f 5 f . . .
                    . . . f f . . f f . . f f . . .
                    """),
                SpriteKind2.Dog)
            animation.run_image_animation(dog,
                [img("""
                        . . 4 4 4 . . . . 4 4 4 . . . .
                        . 4 5 5 5 e . . e 5 5 5 4 . . .
                        4 5 5 5 5 5 e e 5 5 5 5 5 4 . .
                        4 5 5 4 4 5 5 5 5 4 4 5 5 4 . .
                        e 5 4 4 5 5 5 5 5 5 4 4 5 e . .
                        . e e 5 5 5 5 5 5 5 5 e e . . .
                        . . e 5 f 5 5 5 5 f 5 e . . . .
                        . . f 5 5 5 4 4 5 5 5 f . . f f
                        . . f 4 5 5 f f 5 5 6 f . f 5 f
                        . . . f 6 6 6 6 6 6 4 4 f 5 5 f
                        . . . f 4 5 5 5 5 5 5 4 4 5 f .
                        . . . f 5 5 5 5 5 4 5 5 f f . .
                        . . . f 5 f f f 5 f f 5 f . . .
                        . . . f f . . f f . . f f . . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . 4 4 4 . . . . 4 4 4 . . . .
                        . 4 5 5 5 e . . e 5 5 5 4 . . .
                        4 5 5 5 5 5 e e 5 5 5 5 5 4 . .
                        4 5 5 4 4 5 5 5 5 4 4 5 5 4 . .
                        e 5 4 4 5 5 5 5 5 5 4 4 5 e . .
                        . e e 5 5 5 5 5 5 5 5 e e . . .
                        . . e 5 f 5 5 5 5 f 5 e . . . .
                        . . f 5 5 5 4 4 5 5 5 f . f f .
                        . . . 4 5 5 f f 5 5 6 f f 5 f .
                        . . . f 6 6 6 6 6 6 4 4 4 5 f .
                        . . . f 5 5 5 5 5 5 5 f f f . .
                        . . . f 5 4 5 f f f 5 f . . . .
                        . . . f f f f f . . f f . . . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . 4 4 4 . . . . 4 4 4 . . . .
                        . 4 5 5 5 e . . e 5 5 5 4 . . .
                        4 5 5 5 5 5 e e 5 5 5 5 5 4 . .
                        4 5 5 4 4 5 5 5 5 4 4 5 5 4 . .
                        e 5 4 4 5 5 5 5 5 5 4 4 5 e . .
                        . e e 5 5 5 5 5 5 5 5 e e . . .
                        . . e 5 f 5 5 5 5 f 5 e . . . .
                        . . f 5 5 5 4 4 5 5 5 f . f f .
                        . . . 4 5 5 f f 5 5 6 f f 5 f .
                        . . . f 6 6 6 6 6 6 4 f 5 5 f .
                        . . . f 5 5 5 5 5 5 5 4 5 f . .
                        . . . . f 5 4 5 f 5 f f f . . .
                        . . . . . f f f f f f f . . . .
                        """)],
                100,
                True)
            dog.set_position(scene.screen_width(), scene.screen_height() - 20)
            dog.z = 15
            dog.vx = -30
        
        def on_button_pressed():
            nonlocal gameWon
            if dog and dog.overlaps_with(person):
                if gameWon:
                    happyDog(dog)
                    pause(250)
                else:
                    gamejam.win(True)
                    dog.set_velocity(0, 0)
                    person.set_velocity(0, 0)
                    gameWon = True
                    dog.say("<3")
                    happyDog(dog)
                    pause(250)
                    happyDog(dog)
                    pause(250)
                    gamejam.show_instruction("DOG PETTED!", 500)
        controller.any_button.on_event(ControllerButtonEvent.PRESSED, on_button_pressed)
        
        def happyDog(myDog: Sprite):
            animation.run_movement_animation(myDog, "c 0 -10 0 0 0 0", 200, False)
        def makePerson():
            nonlocal person
            person = sprites.create(img("""
                    . . . . . . . . . . . . .
                    . . . f f f f f f . . . .
                    . f f f f f f f f f . . .
                    . f f f f f f c f f f . .
                    f f f f c f f f c f f f .
                    f c f f c c f f f c c f f
                    f c c f f f f e f f f f f
                    f f f f f f f e e f f f .
                    f f e e f b f e e f f f .
                    f f e 4 e 1 f 4 4 f f . .
                    . f f f e 4 4 4 4 f . . .
                    . 4 4 4 e e e e f f . . .
                    . e 4 4 e 7 7 7 7 f . . .
                    . f e e f 6 6 6 6 f f . .
                    . f f f f f f f f f f . .
                    . . f f . . . f f f . . .
                    """),
                SpriteKind.player)
            animation.run_image_animation(person,
                [img("""
                        . . . . . . . . . . . . .
                        . . . f f f f f f . . . .
                        . f f f f f f f f f . . .
                        . f f f f f f c f f f . .
                        f f f f c f f f c f f f .
                        f c f f c c f f f c c f f
                        f c c f f f f e f f f f f
                        f f f f f f f e e f f f .
                        f f e e f b f e e f f f .
                        f f e 4 e 1 f 4 4 f f . .
                        . f f f e 4 4 4 4 f . . .
                        . 4 4 4 e e e e f f . . .
                        . e 4 4 e 7 7 7 7 f . . .
                        . f e e f 6 6 6 6 f f . .
                        . f f f f f f f f f f . .
                        . . f f . . . f f f . . .
                        """),
                    img("""
                        . . . . . . . . . . . . .
                        . . . f f f f f f . . . .
                        . f f f f f f f f f . . .
                        . f f f f f f c f f f . .
                        f f f f c f f f c f f f .
                        f c f f c c f f f c c f f
                        f c c f f f f e f f f f f
                        f f f f f f f e e f f f .
                        f f e e f b f e e f f . .
                        . f e 4 e 1 f 4 4 f f . .
                        . f f f e e 4 4 4 f . . .
                        . . f e 4 4 e e f f . . .
                        . . f e 4 4 e 7 7 f . . .
                        . f f f e e f 6 6 f f . .
                        . f f f f f f f f f f . .
                        . . f f . . . f f f . . .
                        """),
                    img("""
                        . . . f f f f f . . . . .
                        . f f f f f f f f f . . .
                        . f f f f f f c f f f . .
                        f f f f c f f f c f f . .
                        f c f f c c f f f c c f f
                        f c c f f f f e f f f f f
                        f f f f f f f e e f f f .
                        f f e e f b f e e f f . .
                        . f e 4 e 1 f 4 4 f . . .
                        . f f f e 4 4 4 4 f . . .
                        . . f e e e e e f f . . .
                        . . e 4 4 e 7 7 7 f . . .
                        . . e 4 4 e 7 7 7 f . . .
                        . . f e e f 6 6 6 f . . .
                        . . . f f f f f f . . . .
                        . . . . f f f . . . . . .
                        """)],
                150,
                True)
            person.set_position(0, scene.screen_height() - 20)
            person.z = 10
            person.vx = 30
        def makeBackground():
            scene.set_background_color(9)
            scene.set_tile_map(img("""
                . . . . . . . . . .
                . . . . . . . . . .
                . . . . . . . . . .
                . . . . . . . . . .
                . . . . . . . . . .
                6 6 6 6 6 6 6 6 6 6
                d d d d d d d d d d
                f f f f f f f f f f
                """))
            scene.set_tile(13,
                img("""
                    c c c c c c c c c c c c c c c c
                    b b b b b b b b b b b b b b b b
                    d d d d d d d d d d d d d d d d
                    b b b b b b b b b b b b b b b b
                    b b b b b b b b b b b b b b b b
                    b b b b b b b b b b b b b b b b
                    b b b b b b b b b b b b b b b b
                    b 1 1 1 1 d b b b 1 1 1 1 d b b
                    b d 1 1 1 1 b b b d 1 1 1 1 b b
                    b b b b b b b b b b b b b b b b
                    b b b b b b b b b b b b b b b b
                    b b b b b b b b b b b b b b b b
                    b b b b b b b b b b b b b b b b
                    d d d d d d d d d d d d d d d d
                    b b b b b b b b b b b b b b b b
                    c c c c c c c c c c c c c c c c
                    """),
                False)
            scene.set_tile(15,
                img("""
                    5 7 5 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 5 7 7 7 7 7 7 7 7 7 7
                    7 7 7 5 7 5 5 7 7 7 7 7 5 7 7 7
                    7 7 6 5 5 7 5 7 5 5 7 7 7 7 7 7
                    7 7 7 6 5 7 7 5 5 6 7 7 7 7 7 7
                    7 7 7 7 6 7 7 5 6 7 7 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 5 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 5 5 7 7 7
                    7 7 7 7 7 7 7 7 7 7 5 5 6 7 7 7
                    7 7 7 7 7 7 7 7 5 5 7 6 7 7 7 7
                    7 7 7 7 7 7 7 7 7 5 5 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 5
                    7 7 5 7 7 7 7 7 7 7 7 7 7 7 7 5
                    """),
                False)
            scene.set_tile(6,
                img("""
                    c c c c c c c c c c c c c c c c
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 5 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 5 5 7 7 7 7 7 7 7 7 7
                    7 7 6 5 7 7 5 7 5 5 7 7 7 7 7 7
                    7 7 7 6 5 7 7 7 5 6 7 7 7 7 7 7
                    7 7 7 7 6 7 7 5 6 7 7 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 5 7 7 7 7 7 7 7 7 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 5 5 7 7 7
                    7 7 7 7 7 7 7 7 7 7 5 7 6 7 7 7
                    7 7 7 7 7 7 7 7 5 7 7 6 7 7 7 7
                    7 7 7 7 7 7 7 7 7 5 5 7 7 7 7 7
                    7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 5
                    7 7 5 7 7 7 7 7 7 7 7 7 7 7 7 5
                    """),
                False)
        def makeTree(xPos: number):
            nonlocal tree
            tree = sprites.create(img("""
                    . . . . . . . . . . . . . . . c c . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . c c c 6 5 c 6 6 . . . . . . . . . . . .
                    . . . . . . . . . . . . c 6 c 5 5 c 7 6 . . . . . . . . . . . .
                    . . . . . . . . . . . 6 c c 7 5 5 7 c 6 6 . . . . . . . . . . .
                    . . . . . . . . . . c c 7 7 7 7 7 5 7 7 c 6 . . . . . . . . . .
                    . . . . . . . . . 6 6 6 c 6 7 7 7 7 6 c c 6 6 . . . . . . . . .
                    . . . . . . . . c 7 7 7 6 c 7 c 6 7 6 5 7 5 7 6 . . . . . . . .
                    . . . . . . . . c c c 6 6 6 c 6 6 6 6 5 5 6 6 6 . . . . . . . .
                    . . . . . . c 6 6 c c 7 6 6 6 6 6 7 7 7 7 c 6 7 6 6 . . . . . .
                    . . . . . c 7 7 7 c 7 7 6 6 7 6 6 7 7 6 7 7 6 7 7 7 6 . . . . .
                    . . . . . c c 6 6 c c c c 7 7 c 6 7 7 c c 6 6 6 6 6 6 . . . . .
                    . . . . c 6 7 6 6 6 6 6 c 7 c 6 7 6 7 6 7 7 7 7 7 7 6 6 . . . .
                    . . . c c 7 7 7 6 6 6 6 6 6 6 7 7 7 6 7 7 7 7 6 6 7 c 6 6 . . .
                    . 6 6 6 c c 6 6 7 7 6 6 6 6 6 7 7 7 7 7 7 7 7 7 6 6 7 7 6 6 6 .
                    . 6 7 7 7 6 6 7 7 c 6 7 6 6 7 7 7 7 7 7 7 6 6 7 7 6 7 7 7 7 6 .
                    c c 6 6 6 6 c c c 6 7 7 6 7 7 7 6 7 7 7 7 7 6 c c 7 7 6 7 6 6 6
                    c 6 6 6 7 7 7 6 6 7 7 6 6 7 7 6 c 7 7 6 7 7 7 c 6 7 7 7 6 c 6 6
                    . c 6 7 7 7 6 6 6 c c c 6 6 7 c 6 7 6 c c 6 6 6 6 6 7 7 7 6 c .
                    . c c 6 6 6 6 7 6 6 6 6 6 c c 6 6 6 6 6 6 6 6 7 7 6 c c 6 6 6 .
                    . . . 6 6 7 7 6 c 6 6 6 6 6 6 6 6 6 6 7 7 6 6 7 7 6 6 c c c c .
                    . . . c c 7 6 c 6 6 7 6 6 6 6 6 6 6 7 6 7 7 6 6 7 7 7 6 c . . .
                    . . . 6 c c c c 6 7 7 6 6 6 6 6 6 7 7 6 7 7 7 c 7 7 6 6 6 . . .
                    . . . . . . 6 c c c 7 c 6 7 7 6 7 7 7 6 c 7 7 6 c c . . . . . .
                    . . . . . . . . c c c 6 7 7 7 c 6 7 7 7 6 c c 6 . . . . . . . .
                    . . . . . . . . . . . c c 7 7 c 6 7 7 6 6 . . . . . . . . . . .
                    . . . . . . . . . . . . . 6 c 6 6 6 6 . . . . . . . . . . . . .
                    . . . . . . . . . . . . f f e e e e f . . . . . . . . . . . . .
                    . . . . . . . . . . f f e e e e e e e e f . . . . . . . . . . .
                    . . . . . . . . . . . . . f e e e f f e . . . . . . . . . . . .
                    . . . . . . . . . . . . . . f e f . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . f e f . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . f . . . . . . . . . . . . . . . .
                    """),
                SpriteKind2.Tree)
            tree.set_position(xPos, 78)
        
        def on_on_overlap2(sprite2, otherSprite2):
            if not (gameWon):
                gamejam.show_instruction("A!", 500)
        sprites.on_overlap(SpriteKind.player, SpriteKind2.Dog, on_on_overlap2)
        
        def makeCloud(xPos2: number):
            nonlocal cloud
            cloud = sprites.create([img("""
                        . c c c c c c c c . . . . . . . . . . . .
                        c c 1 1 1 1 1 c c c c c c c c c c c . . .
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . . .
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . . . .
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . . . .
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c c c .
                        . c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c .
                        . c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c c
                        . . c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c
                        . . . c c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c
                        . . . . . c c 1 1 1 1 1 1 1 1 1 c c 1 1 c
                        . . . . . . c c c 1 1 1 1 c c c . c c c c
                        . . . . . . . . c c c c c . . . . . . . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . c c c c c c c .
                        . . . . . . . . . . . . . . . c 1 1 1 1 1 c c
                        . . . . . . . . . . . . . . . c 1 1 1 1 1 1 c
                        . . . . . . . . . . . . . . c 1 1 1 1 1 1 1 c
                        . . . . . . . . . . . . . . c 1 1 1 1 1 1 1 c
                        . c c c c c c c c . . . . . c 1 1 1 1 1 1 1 c
                        c c 1 1 1 1 1 c c c c c c c 1 1 1 1 1 1 1 1 c
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c c
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c c .
                        . c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        . c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        . . c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        . . . c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        . . c c 1 1 1 1 1 1 1 1 1 1 1 1 c c 1 1 c . .
                        . c 1 1 1 1 1 1 1 1 1 1 1 1 c c . c c c c . .
                        . c 1 1 1 1 1 1 1 1 1 1 1 c c . . . . . . . .
                        . c 1 1 1 1 1 1 1 1 1 1 1 c . . . . . . . . .
                        . c 1 1 1 1 1 1 1 1 1 1 c c . . . . . . . . .
                        . c 1 1 1 1 1 1 1 c c c c . . . . . . . . . .
                        . c c c 1 1 1 1 c c . . . . . . . . . . . . .
                        . . . c c c c c c . . . . . . . . . . . . . .
                        """),
                    img("""
                        . . . . . . . . . . . c c c c c . . . . . . . . . . . . .
                        . . . . . . . . c c c c 1 1 1 c c . . . c c c c c . . . .
                        . . . . . . . c 1 1 1 1 1 1 1 1 1 c c c c 1 1 1 c c c . .
                        . . . . . c c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        . c c c c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c . .
                        c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c c .
                        c c c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c .
                        . . . c c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c c
                        . . . . . c c 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 c
                        . . . . . . c c 1 1 1 1 c c c c 1 1 1 1 1 1 1 1 1 1 1 1 c
                        . . . . . . . c c c c c c . . . c c c c 1 1 1 1 1 1 1 c .
                        . . . . . . . . . . . . . . . . . . . c c c c c c c c . .
                        """)][randint(0, 2)],
                SpriteKind2.Cloud)
            cloud.set_position(xPos2, randint(10, 90))
            cloud.z = -5
            cloud.vx = -5
            cloud.set_flag(SpriteFlag.GHOST, True)
        makeBackground()
        makeDog()
        makePerson()
        makeTree(40)
        makeTree(130)
        for index in range(4):
            makeCloud(20 + index * 50)
        gamejam.show_instruction("PET!", 500)
@namespace
class _balloon:
    def main3():
        pumped = 0
        balloon: Sprite = None
        balloonImages: List[Image] = []
        pump: Sprite = None
        gameStart = 0
        
        def on_button_released():
            if gameStart == 1:
                pump.set_image(img("""
                    . f f f f f f f f f f f f f f .
                    . f 4 4 4 4 4 4 4 4 4 4 4 4 f .
                    . f f f f f f f f f f f f f f .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . f f f f f f f f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    f f f f f e e e e e e f f f f f
                    f e e e e e e e e e e e e e e f
                    f e e e e e e e e e e e e e e f
                    f f f f f f f f f f f f f f f f
                    """))
        controller.any_button.on_event(ControllerButtonEvent.RELEASED, on_button_released)
        
        # gane.onUpdate
        def initBalloon():
            nonlocal balloonImages, balloon
            balloonImages = [img("""
                    . . f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 9 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f f 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 9 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 9 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f f 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f f 8 8 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . . . f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f f 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f f 8 8 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . . . . f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f f 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f f 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f f 8 8 8 8 8 8 8 8 c c f f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f f 8 8 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . . . . . f f f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f f 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f f 8 8 8 8 8 8 8 8 8 8 c c f f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f f 8 8 8 8 8 8 c c f f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f f 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . . . . . . f f f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f f 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . .
                    . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f f 8 8 8 8 8 8 8 8 8 8 c c f f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f f 8 8 8 8 8 8 c c f f . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . f f 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . . . . . . . . . f f f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . f f f 8 8 8 8 8 8 8 8 f f f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . .
                    . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . .
                    . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f f . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 c c c f f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . f f f 8 8 8 8 8 8 c c f f f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . f f 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . . . . . . . . . . f f f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . f f f 8 8 8 8 8 8 8 8 f f f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . . .
                    . . . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    . . . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . .
                    . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . .
                    . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f f . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 c c c f f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . f f f 8 8 8 8 8 8 c c f f f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . f f 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """),
                img("""
                    . . . . . . . . . . . . . . . . f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . f f f 8 8 8 8 8 8 8 8 8 8 f f f . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . . .
                    . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . . .
                    . . . . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . . .
                    . . . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . . .
                    . . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . . .
                    . . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    . . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                    . . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . .
                    . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . .
                    . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . .
                    . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . .
                    . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . .
                    . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . .
                    . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . .
                    . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . .
                    . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . .
                    . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . .
                    . . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c f . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c f f . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . f f 8 8 8 8 8 8 8 8 8 8 8 c c c f f . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . f f f 8 8 8 8 8 8 c c f f f . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . f f 8 8 8 c f f . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                    """)]
            balloon = sprites.create(balloonImages[0], SpriteKind.player)
        
        def on_button_pressed2():
            nonlocal pumped
            if gameStart == 1:
                music.play_tone(659, music.beat(BeatFraction.SIXTEENTH))
                pump.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . f f f f f f f f f f f f f f .
                    . f 4 4 4 4 4 4 4 4 4 4 4 4 f .
                    . f f f f f f f f f f f f f f .
                    . . . . . . f 4 4 f . . . . . .
                    . . . . f f f f f f f f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 5 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    . . . . f 2 2 2 2 e e f . . . .
                    f f f f f e e e e e e f f f f f
                    f e e e e e e e e e e e e e e f
                    f e e e e e e e e e e e e e e f
                    f f f f f f f f f f f f f f f f
                    """))
                pumped += 1
        controller.any_button.on_event(ControllerButtonEvent.PRESSED, on_button_pressed2)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("PUMP!", 500)
        gameStart = 0
        scene.set_background_color(13)
        initBalloon()
        pump = sprites.create(img("""
                . f f f f f f f f f f f f f f .
                . f 4 4 4 4 4 4 4 4 4 4 4 4 f .
                . f f f f f f f f f f f f f f .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . . . f 4 4 f . . . . . .
                . . . . f f f f f f f f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 5 2 2 2 e e f . . . .
                . . . . f 2 2 2 2 e e f . . . .
                . . . . f 2 2 2 2 e e f . . . .
                . . . . f 2 2 2 2 e e f . . . .
                . . . . f 2 2 2 2 e e f . . . .
                . . . . f 2 2 2 2 e e f . . . .
                f f f f f e e e e e e f f f f f
                f e e e e e e e e e e e e e e f
                f e e e e e e e e e e e e e e f
                f f f f f f f f f f f f f f f f
                """),
            SpriteKind.player)
        pump.set_position(100, 89)
        gameStart = 1
        
        def on_on_update2():
            balloon.right = 94
            balloon.bottom = 104
            if pumped < 20:
                balloon.set_image(balloonImages[Math.floor(pumped / 2)])
                balloon.right = 94
                balloon.bottom = 104
                animation.run_image_animation(balloon,
                    [img("""
                            . . . . . . . . . . . . . . . . . . . . . . . f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . f . . 8 . f . f f . 8 8 . . . . f . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . f f . 8 f 8 f 8 8 8 8 8 8 8 8 8 8 . f . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . f f . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . f f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f 8 f . . . . . . . . . . . . . . . . . . . .
                            . . . . . f . . f f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f f f f . . . . . . . . . . . . . . . . .
                            . . . . f . . . . 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f 8 f f . . . . . . . . . . . . . . . .
                            . . . . f f . . 8 f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . . . . .
                            . . . . . f f 8 f 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . . . . .
                            . . . . . f f 8 f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . . . . . . . . . . . . . .
                            . . . . . . 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . . .
                            . . . . 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f 8 f . . . . . . . . . . . . .
                            . . f f f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f 8 . . . . . . . . . . . . .
                            . . . f 9 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . .
                            . . . f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . f 8 . . . . . . . . . . . .
                            . f 8 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . f . . . . . . . . . . .
                            . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . f . . . . . . . . . .
                            f . . 9 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . f . . . . . . . . .
                            . . 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f f . . . . . . . . .
                            f 8 f 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . f f f . . . . . . . . .
                            . . 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . f . . . . . . . . . .
                            . 8 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f . 8 8 . . . . . . . . .
                            . . 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . .
                            . f 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . .
                            f . 8 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . .
                            . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 . . . . . . . . . .
                            f . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c 8 8 8 . . . . . . . . . .
                            . f . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c 8 . . . . . . . . . . .
                            . . f . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c 8 . . . . . . . . . . . .
                            . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c 8 8 8 . . . . . . . . . . .
                            . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 c 8 . . . . . . . . . . .
                            . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . 8 8 . . . . . . . . . . . .
                            . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . . .
                            . . . f 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 . . . . . . . . . . . . .
                            . . . . . 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c . . 8 . . . . . . . . . . . . . .
                            . . . . . . . 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c c 8 8 . . . . . . . . . . . . . .
                            . . . . . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c c . f f . . . . . . . . . . . . . .
                            . . . . . . . . . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c c . c c f f . . . . . . . . . . . . . .
                            . . . . . . . . f 8 . f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . c c c c . . c . . . . . . . . . . . . . . . .
                            . . . . . . . . . f . f f 8 f 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . 8 c c . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . f . f . 8 f 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . 8 8 8 8 8 8 8 8 8 c c 8 . . . . . . 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . f 8 f f 8 8 8 c f f . . c . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                            """),
                        img("""
                            . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . 8 . . . . 8 . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 . 8 . . . . . . 8 8 . . 8 8 . . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . 8 . 8 8 8 . . . . 8 8 8 8 8 . . . 8 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 8 8 8 . . . . 8 8 8 8 8 . . 8 8 8 8 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . f . . . . . 8 8 8 . 8 . . . . 8 8 8 8 8 . 8 8 8 . . 8 . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . f . . . 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 . 8 8 . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . 8 . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 . f . f f . . . . . . . . . . . . . . . . .
                            . . . . . . . . . 8 8 8 . 8 8 8 . 8 8 8 8 8 . 8 8 8 8 8 . . 8 . 8 . f f . f . . . . . . . . . . . . . . . .
                            . . . . . . . . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 . 8 8 f 8 8 8 . . . . . . . . . . . . . . .
                            . . . . . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . 8 8 . . . . . . . . . . . . . .
                            . . . . 8 8 . 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 f . 8 8 8 . 8 8 . 8 . . . . . . . . . . . . . .
                            . . . . 8 8 8 . 8 8 8 . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . .
                            . . . . . 8 . 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 f . . . . . . . . . . . .
                            . . . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f . . . . . . . . . . . .
                            . . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 . 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 . . . . . . . . . . . . .
                            . . . . 8 8 . 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . .
                            . 8 9 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . .
                            . 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 . . . . . . . . . . . .
                            8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 . 8 8 . . . . . . . . . . . . .
                            . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . .
                            . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . . . . .
                            . . 8 . 8 8 8 . 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 . . . . 8 . . . . . . .
                            . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 . 8 . 8 . . . . . . . .
                            . . . 8 9 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . . .
                            . . . 9 9 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . . . .
                            8 . 8 . 8 8 8 8 8 8 8 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . . . . . . .
                            . 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 . . . . . . . . . . . . . .
                            . . f f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . .
                            . 8 8 8 f 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . . . . . . .
                            . 8 8 8 8 8 8 8 . 8 8 8 8 8 . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 . 8 8 . . . . . . . . . . . . .
                            . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 . 8 8 . . 8 8 . . . . . . . . . . . . .
                            . . 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 . . . . . . . . . . . . .
                            . 8 . 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 . . . . . . . . . . . . .
                            . . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . 8 . . . . . . . . . . . . . .
                            8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 . 8 8 8 8 8 8 . 8 8 8 8 . 8 8 . 8 8 8 8 c . . . . . . . . . . . . . . . . . .
                            . . 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 c 8 . . . 8 . . . . . . . . . . . . . .
                            . . 8 . . . 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 . . . . 8 . . . . . . . . . . . . .
                            . . . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . c . . . . . . . . . . . . . .
                            . . . . . 8 8 8 . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . 8 . . . 8 . . . . . . . . . . . . . . . . . .
                            . . . 8 . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . 8 . . . . . . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . . 8 . 8 . . . 8 c c . . . . . . . . . . . . . .
                            . . . 8 . . . . . . 8 . 8 8 8 8 . . 8 8 8 8 8 8 8 8 8 . . . . 8 . . . . 8 8 . . . . . . . . . . . . . . . .
                            . . . . . . . . 8 . . 8 8 8 8 8 8 8 f 8 8 8 8 8 c c 8 . . . . 8 . 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . 8 8 8 8 8 8 8 8 8 8 8 8 f 8 8 8 c f f . . c . . . . . 8 . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . 8 . 8 8 8 8 8 8 . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 . 8 . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                            """),
                        img("""
                            . . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . 8 . . . 8 . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . 8 . 8 8 8 . . 8 . 8 . 8 . . . . . 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 . . . . . 8 8 8 8 8 . 8 8 8 . . . . . . . 8 . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 8 . . 8 8 8 8 8 8 . 8 . 8 8 8 . . . . . . . . 8 . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . 8 . . 8 8 8 8 8 8 . . . . 8 8 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . 8 8 . . . . 8 8 . 8 8 8 . . . 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 . 8 8 8 8 . 8 . . . . . . 8 8 8 . . . . . 8 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 8 8 8 8 8 . . 8 8 . . . . 8 8 . . 8 . . . . . . . . . . . 8 . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 8 . 8 8 8 8 8 . . . . . . . 8 . . 8 . . . . . . . . . . . 8 . 8 . . . . . . . . . . .
                            . . . . . . . . . . . 8 . 8 . 8 8 8 8 8 8 8 . . . . . 8 8 . . . . 8 8 . . . . . . . 8 8 . . . . . . . . . . . .
                            . . . . . 8 . . . . . . 8 8 8 8 8 8 8 8 8 . . . . . . . 8 . . . . 8 . . . . . . 8 8 . 8 . . . . . . . . . . . .
                            . . . . . . 8 8 . 8 . . 8 8 . 8 8 8 8 8 8 8 . 8 . . 8 . . . . . . . . . 8 . . 8 8 8 8 . . 8 . . . . . . . . . .
                            . . . . . 8 8 . 8 8 . 8 . . . 8 8 8 8 8 8 8 . . 8 8 8 8 . 8 . . . . 8 . 8 8 . . 8 8 8 8 8 . . 8 . . . . . . . .
                            . . . . . . . 8 8 8 . . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 . 8 . . . 8 . . . . 8 8 8 . . 8 8 8 8 8 . . . . . . . . . .
                            . . . . 8 . 8 . 8 . 8 8 8 8 8 . . 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 . . 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . .
                            8 . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . .
                            . . 8 . . . 8 8 8 8 8 8 . . 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . .
                            8 . . . 8 8 8 8 8 8 8 . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . .
                            . . . . 8 8 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . 8 8 8 8 8 8 . 8 8 8 . . . . . . .
                            . . . 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . 8 . . . . . . .
                            . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 . . . . . 8 8 . . . . . .
                            . . . 8 . 8 8 8 8 8 8 8 8 8 . 8 . . 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . 8 8 8 8 . 8 8 8 . . . . 8 . . 8 . . . . . .
                            . 8 . 8 . 8 8 8 8 8 8 8 8 8 . 8 . 8 8 8 8 . 8 8 8 . 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 . . . . . 8 . . . . . .
                            . 8 8 8 8 . . 8 8 8 . 8 8 8 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . 8 . . . . . 8 8 8 . . . . .
                            . . . 8 8 8 8 8 8 . 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 . 8 . 8 . . . . . 8 8 . . . . .
                            . 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . 8 . . . . 8 . . . . . . .
                            . . . 8 8 8 8 8 . 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 . . 8 . . . . . . . 8 . . . . . .
                            . . . . 8 8 . 8 . . . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . 8 8 . . . . . . . . . . . . .
                            . . . . 8 . . . . 8 . . 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . 8 . . . .
                            . 8 8 8 8 . 8 8 . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 . . . . . . . . . . . . . . .
                            8 8 8 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 . . 8 8 8 8 8 8 8 . . . . . . . . . . . . . . . . .
                            8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . . 8 8 8 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . 8 . . . . . . . . .
                            . . 8 . 8 . 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . 8 . . . . . . . . . . .
                            . 8 . 8 . . 8 8 8 8 . 8 8 . 8 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . 8 8 . . . . . . . . . .
                            8 8 8 . . . 8 8 8 8 8 . . 8 8 8 . . 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 . . 8 8 . . 8 . 8 . . . . . . . . . . .
                            . . . 8 . 8 8 8 8 8 8 . 8 8 8 . . 8 8 8 8 8 8 8 8 . 8 8 8 8 8 . 8 8 8 8 8 . . . . . . . 8 8 8 . . 8 . . . . . .
                            . . . 8 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 . 8 8 8 8 . 8 . . . . . . . . . . . . . . . . . . . .
                            8 8 . 8 8 8 8 . 8 8 8 8 8 8 . 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 . . 8 8 . . . . . . . . . . . . . . . . . . . . .
                            . 8 8 8 8 8 . 8 8 8 8 8 . 8 8 . 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . 8 8 8 8 . 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . . . . . . . . .
                            . . 8 8 . . . 8 8 8 8 8 . . 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 . 8 . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . 8 8 . . 8 . 8 8 8 8 8 . . 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 c . 8 . . . . . . 8 . . . . . . . . . . . . . . . .
                            . 8 8 . . 8 8 8 8 8 8 8 8 . 8 8 . 8 . . 8 f 8 8 8 8 8 8 8 . 8 c 8 8 . . . . 8 8 . . . . . . . . . . . . . . . .
                            . . . . . 8 8 8 8 8 8 . . 8 . 8 8 8 8 8 f 8 8 8 8 8 c c 8 . . . 8 8 8 . 8 . . . 8 . . . . . . . . . . . . . . .
                            . . . . . . . . 8 8 . . . . . 8 8 8 8 8 8 f 8 8 8 c f f . . c c 8 . . . 8 8 8 . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 . . 8 8 8 8 . . . f 8 c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . 8 . . 8 8 8 . . 8 . . . f c c f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . 8 . . . 8 8 8 . 8 8 . . . . . . . . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . 8 8 . . 8 8 . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e
                            """),
                        img("""
                            . . . . . . . . . . . . . 8 . . . . . 8 . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . 8 8 . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . 8 8 8 8 8 . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . 8 8 8 8 8 . 8 . 8 8 8 8 . . . 8 8 . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 8 . 8 . . 8 8 8 8 8 8 8 . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . 8 . . 8 . . . 8 8 8 8 8 8 8 . . 8 . . . . . 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 . . 8 . 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . 8 . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . 8 . . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . 8 . . 8 . 8 . 8 . . 8 . . 8 . . . . . . . . . . . .
                            . . . . . . . . . 8 8 . . . 8 . 8 8 8 8 8 8 8 8 8 8 . 8 . 8 8 . . . 8 . 8 . 8 . 8 8 8 . . 8 . . . . . . . . . .
                            . . . 8 . . . . . . . 8 . . . 8 . 8 8 8 8 8 . . . . . . . 8 . . . 8 . 8 . 8 8 . 8 . . 8 8 . . . . . . . . . . .
                            . . . . 8 . . . . 8 8 8 8 . . . . 8 8 8 8 8 8 8 . . . 8 8 . 8 8 8 . 8 8 8 . 8 . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . 8 . 8 . . . . 8 8 8 8 8 . . . . . 8 8 . 8 . 8 8 . 8 . . 8 . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 . 8 8 8 8 8 8 8 8 8 8 8 . . . 8 8 8 8 8 8 8 . . . . 8 . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . 8 8 8 8 8 . 8 8 8 . 8 . 8 8 8 . 8 . . . 8 . . . 8 . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . 8 8 8 8 . . . 8 . . . . . 8 8 8 8 . . 8 8 8 . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . 8 8 . 8 . . 8 8 8 . . . . . . . 8 . 8 8 8 . 8 8 8 . . . . . 8 8 . . . . . . . . . . . . .
                            . . . . . . . 8 . 8 8 8 . 8 8 . . . 8 8 8 . . . . . . . . 8 . . . . . . 8 8 . . 8 8 8 8 8 8 . . . . . . . . . .
                            . . . . . . . . 8 . 8 8 8 . . . 8 8 8 8 . . 8 . 8 . 8 . 8 8 8 . . . . . 8 8 8 . . . 8 8 8 8 . . . . . 8 . . . .
                            . . . . . 8 . . 8 8 . . 8 . . . 8 . 8 8 8 8 8 8 . 8 . 8 8 8 . . . 8 8 . . 8 8 . . 8 . . 8 8 8 8 8 . 8 . . . . .
                            . . 8 8 8 . 8 . 8 . 8 . 8 8 . 8 8 8 8 . 8 8 . . 8 8 8 8 8 8 8 . . 8 8 8 8 8 . 8 . 8 8 . . . 8 8 8 8 . . . . . .
                            . 8 8 8 8 8 8 8 8 8 . 8 8 . . 8 8 8 8 . 8 8 8 8 8 8 8 8 . . 8 . 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 . 8 8 . . . . .
                            . . 8 . 8 8 8 8 . . . 8 . 8 . 8 8 8 8 8 . 8 8 8 8 8 . . . . . . 8 8 . 8 8 8 8 8 . 8 8 . 8 8 . . 8 . . . . 8 . .
                            . 8 . 8 8 8 8 8 . 8 8 8 8 . 8 8 8 8 8 8 . . 8 8 8 8 8 . . 8 8 . . . 8 . 8 8 8 8 8 8 . . 8 . . . . . . . . . . .
                            . . . 8 . 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 . . 8 8 8 8 . 8 8 . . . . . . . . 8 8 8 8 . . . . . . . . . . . . . . .
                            . . 8 8 8 8 8 8 8 8 8 8 . . 8 8 . . 8 8 8 . . 8 8 8 8 . 8 8 . . . . . . . 8 8 . . 8 8 . 8 . . . . . . . . . . .
                            . . 8 . 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 . . . 8 8 8 . 8 . . . . . . . . . 8 . 8 8 . . . . 8 . . . . . . .
                            . . . . . 8 8 8 8 8 8 8 . . 8 . 8 8 8 8 . 8 8 . . . 8 8 . 8 8 8 8 8 . . . . . . . . . . . . . 8 8 8 . . . . . .
                            . . 8 . 8 8 8 8 8 8 8 . . 8 8 8 8 8 8 8 8 8 8 . . 8 . . 8 . . 8 8 . . . . 8 . 8 . . . 8 . . . . . . . . . . . .
                            . . 8 8 8 8 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 . . . . . . . . . . . . . 8 8 . 8 . . . . 8 . . . . . . . . . . . .
                            . 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . . 8 . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . .
                            . . 8 . . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 . . 8 . 8 . . . . . . . . . . . . . . 8 8 . . . . . 8 . . . . . . .
                            . 8 . . . 8 8 8 8 8 8 8 . . 8 8 8 8 8 8 8 8 8 8 8 8 . 8 . . . . . . . . . . . . 8 . . . . . . . 8 . . . . . . .
                            8 8 8 . . . 8 8 8 8 8 8 . 8 . 8 8 8 8 . 8 8 8 8 8 . 8 8 . 8 . . . . . . 8 . 8 . . . . . . 8 . . . . . . . . . .
                            . 8 8 8 8 8 . 8 8 8 . 8 8 . . 8 8 8 . . . . 8 8 8 8 . 8 8 8 . 8 . . . . 8 8 8 8 . . . . . . . . . . . . . . . .
                            . 8 8 8 8 8 . . 8 8 8 . . . 8 . 8 . . . . 8 . 8 8 8 . . 8 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . .
                            . 8 8 8 8 8 . . . . . . . 8 8 . 8 8 . . 8 . . 8 . . 8 . 8 . 8 . 8 . . . . . . . . . . . . . . . . . . . . . . .
                            8 8 8 . . 8 . . . 8 8 . . . 8 . 8 8 8 . 8 . . . 8 . 8 8 8 8 8 8 . c . . 8 . 8 . . . . . . . . . . . . . . . . .
                            . 8 8 8 . . . . 8 . . . 8 . . 8 8 8 . 8 . . . . 8 8 8 8 . 8 8 8 8 c c 8 8 8 8 8 . . . . . . . . . . . . . . . .
                            8 8 8 8 . 8 8 . . . . . 8 8 8 8 8 . . 8 . . 8 8 . 8 8 8 8 8 8 8 c c 8 c 8 8 8 . . . . . . . . . . . . . . . . .
                            8 . 8 8 . 8 8 . . . . . 8 8 8 8 8 . . . . . 8 8 8 8 8 8 8 8 8 c c 8 8 c . 8 8 . . . . . 8 . . . . . . . . . . .
                            8 . . 8 8 . 8 8 . 8 . . 8 8 8 8 8 . . . 8 8 8 8 8 . 8 8 . . . 8 8 c 8 . . 8 8 8 . . . . 8 . . . . . . . . . . .
                            8 . 8 8 . 8 . 8 8 8 . . 8 8 8 8 8 . 8 . 8 8 8 . . . . 8 8 . . . 8 . . 8 8 . 8 . . . . 8 . . . . . . . . . . . .
                            8 . . . 8 8 8 8 . . 8 . 8 8 8 8 . . . 8 8 8 8 . . . 8 . 8 . . . . 8 . . 8 . . 8 8 . . . . . . . . . . . . . . .
                            . . . . . . . . 8 . 8 8 . 8 . . 8 8 8 8 8 8 . 8 . . . . . 8 . 8 c . . . . 8 8 . . . . . . . . . . . . . . . . .
                            . . 8 8 . . 8 8 . . 8 8 . 8 8 8 8 8 8 8 . 8 . . . f . . 8 . 8 8 8 c . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . 8 . . . 8 8 . . . . . 8 . . . . . . . f . . 8 . . . 8 8 . . . . . . . . . . . . . . . . . . . . .
                            . . . . 8 . . . . . . 8 8 8 . . . . . . . . . . . f . . 8 8 8 c . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e e e
                            """),
                        img("""
                            . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 8 8 . . . . . . . . . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . . . 8 8 8 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . 8 . 8 . . . . . . . 8 . 8 8 8 . . . . . . . . . . . . 8 8 . . . . . 8 . 8 . . . . . . . . . . . . . . .
                            . . . . . . 8 . . . . . . . . . 8 8 8 . . 8 8 8 8 8 8 . . . . . . 8 . 8 . . . . 8 8 . 8 . 8 . . . . . . . . . . . .
                            . . . . . 8 8 8 . . . . . . . . . 8 8 8 . . 8 8 . 8 8 . . . . . . . . 8 8 8 . 8 . . 8 . 8 . 8 . . . . . . . . . . .
                            . . . . 8 8 8 . 8 8 8 . . . . . 8 . 8 8 8 . 8 . 8 8 . 8 . . . . . . 8 8 8 . 8 8 . . 8 8 8 8 8 . . . . . . . . . . .
                            . . . . . . . . 8 . . . . 8 . . . 8 8 . . 8 . 8 8 8 . . 8 . . . 8 8 8 8 8 . 8 8 8 8 . 8 8 8 . 8 . . . . . . . . . .
                            . . . . . . . 8 8 . . . . 8 . 8 8 . 8 8 . . . . 8 8 8 8 8 8 . . . . . 8 . 8 8 8 8 8 8 . . . 8 . . . . . . . . . . .
                            . . . . . . . 8 . 8 . . . 8 8 8 8 8 . 8 8 8 8 8 8 8 8 8 8 8 8 . . 8 . 8 . 8 8 8 . 8 8 8 . . 8 . . . . . . . . . . .
                            . . . 8 8 . 8 8 8 . . . . . 8 8 8 8 8 8 8 8 8 8 8 . 8 8 8 8 . 8 8 . 8 8 . . 8 8 . 8 . . . . . . . 8 . . . . . . . .
                            . . . 8 . . . 8 8 . . 8 . . 8 8 8 8 8 8 . 8 8 8 . 8 . 8 8 8 8 . 8 8 8 8 . . . 8 8 . . . . . . . . . . . . . . . . .
                            . . . . 8 . 8 8 8 8 8 . 8 . 8 8 8 8 8 8 8 8 8 . . . . . 8 8 8 . 8 . . . . . 8 8 8 . 8 8 8 . 8 8 . . . . . 8 . . . .
                            . . . 8 . 8 8 8 8 . 8 . . 8 . . 8 8 8 8 8 . 8 8 . . . . 8 8 . 8 . . 8 8 . . 8 . . 8 8 8 . 8 8 8 . . . . . 8 8 8 . .
                            . . . . . 8 8 8 8 8 . . 8 8 8 8 . . 8 8 8 . . . . 8 8 8 8 8 8 . . . . 8 8 8 . . . . . 8 8 8 8 . 8 . . 8 8 . . . . .
                            . . . . . . 8 . 8 8 . 8 8 . 8 8 8 8 8 8 8 . . 8 . 8 8 . 8 . . . . 8 . . 8 8 . . . . . . 8 8 8 . . . . . . . . . . .
                            . . . . . . 8 . 8 8 8 . . . 8 8 8 8 8 8 . . . 8 8 . . 8 . . 8 . 8 8 . . 8 8 . . . 8 . . . 8 8 . . . 8 . . . . . . .
                            . . . 8 . 8 . 8 . . . . . . 8 . 8 . 8 . 8 . 8 8 8 . . . 8 8 8 . 8 . . 8 . . . . . 8 8 8 . 8 8 8 . . . . . . . . . .
                            8 . . . . 8 . 8 8 . . . . . . . 8 . 8 8 . 8 . 8 . . . 8 8 . . 8 . . . . 8 . . . . 8 8 8 8 . . . . . . . . . . . . .
                            8 . 8 . 8 8 . 8 8 . . 8 . . . . 8 . . . . . . . 8 . 8 . . . . . . . . . . . . . . 8 8 . . 8 . . . . . . . . . . . .
                            8 . . 8 8 8 8 8 8 . . 8 . . . . . . . 8 8 . . 8 . 8 8 8 . . . . . . . . . . 8 . 8 8 8 . 8 8 . 8 8 8 . . . . . . . .
                            . . 8 . . 8 8 8 . 8 . . . . . . . . . . 8 . . . 8 . . . . . . . . . . . . 8 . . . . . . . . 8 8 . . 8 . . . . . . .
                            . . . . . . 8 8 8 8 . . . . . . . . . 8 8 . 8 . 8 . 8 . . 8 8 . . . . . 8 . 8 8 . 8 8 8 8 8 8 8 . . 8 . . . . . . .
                            . . . . . 8 8 8 . 8 8 8 . . . . . 8 . 8 . 8 8 . 8 . . . . . 8 . 8 . 8 . . . . . 8 . . 8 . 8 8 . 8 . . . . . . . . .
                            8 8 8 . . 8 . 8 8 8 . 8 . 8 . . . . 8 . . . . . . . . . . 8 8 8 8 8 8 . . 8 . 8 . 8 8 8 . . . 8 . . . . . . . . . .
                            . 8 8 8 . . 8 . . . . . 8 . . . . . 8 . 8 . 8 . . . . 8 8 . 8 8 . . 8 . . . . 8 8 . . . 8 8 . . . . . . . . . . . .
                            . 8 . . 8 . . . . . . . . 8 . . . . 8 8 8 8 . . . . . 8 . . 8 8 . . . . 8 8 8 . . 8 . . 8 8 . 8 . . . . . . . . . .
                            . 8 8 8 . . . 8 . 8 . . . . . . 8 . 8 8 8 8 8 8 8 8 8 . 8 8 8 . . . . . . . 8 . 8 . 8 . . . . . . . . . . . . . . .
                            8 . . 8 . . 8 . . . . . . . . . 8 8 8 8 8 . . 8 . 8 8 8 8 8 8 8 8 . . . . . 8 . . . . . . 8 . . . . . . . . . . . .
                            . . . . . 8 . 8 . 8 . 8 . . . . . . 8 8 8 . . 8 . 8 . 8 8 . 8 . 8 . . . . . . . . 8 . . . . . . . . . . . . . . . .
                            . . . . . . 8 8 . 8 . . 8 8 8 8 . . 8 8 8 8 8 8 . . 8 8 . 8 . . . . . . . . . . 8 8 8 . . . . . . . . . . . . . . .
                            . . . . . . 8 . 8 8 . . . 8 . 8 8 8 . 8 8 8 . 8 . . . . . . . . 8 . . . . . . . . . . 8 8 . 8 . . . . . . . . . . .
                            . . . . . . 8 8 8 8 8 8 8 8 8 8 8 . . 8 8 8 8 8 8 . . 8 . . 8 . . . . . . . . . . . 8 8 8 8 . . . . . . . . . . . .
                            . . . . . 8 . . . 8 8 8 8 8 8 8 8 . . . . . 8 . . 8 . . . . . . . . . . 8 . . . . . 8 8 . . . . . . . . . . . . . .
                            . . . . . . . . 8 . . . 8 8 . 8 8 . . . 8 . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . .
                            . . . . . . . . 8 . . . 8 8 . 8 . . . . 8 . . . 8 8 . . . 8 . 8 . . . . . . . 8 8 . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 . . 8 8 . . . . . . . . . . . . 8 . . . . . . . 8 8 8 . . 8 . . . . . . . . . . . . . . .
                            . . . . . . . 8 . . . . . . . 8 . 8 . . . . . 8 8 . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . .
                            . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . 8 . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . 8 . . 8 . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e e e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e e e e e e
                            """),
                        img("""
                            . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . 8 8 8 . . . . . . . . . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . . . 8 8 8 8 . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . 8 8 . . . . . . 8 . . . . . . . . . . . . . . .
                            . . . . . 8 . 8 . . . . . . . . . . . . . . . . . . . . . . . . 8 8 . . . . . . . 8 . . . . . . . . . . . . . . .
                            . . . . . 8 . . . . . . . . . . . . . . . . . 8 8 8 . . . . . . . 8 8 . 8 8 8 . 8 8 8 . . . . . . . . . . . . . .
                            . . . . 8 8 8 . . . . . . . . . . 8 . 8 . . . 8 . 8 . . . . . . . 8 . 8 8 8 . . . . 8 8 . 8 . . . . . . . . . . .
                            . . . 8 8 8 . 8 . . . . . . . . . . . . . . 8 . . . 8 . . . . . . . . 8 . 8 8 . . . 8 8 . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . 8 . 8 . . . . . . . . . . . . . . . . . . . . . . 8 . . 8 8 8 8 . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . 8 . 8 . . . . . . . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . .
                            . . . . . . . . 8 . . . . . . . 8 . 8 8 . . . . . . . . . . . . . . . . . . 8 . 8 8 . . . . . . . . . . . . . . .
                            . . 8 8 . 8 . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . . . . 8 8 . . . . . 8 . . . . . . . . .
                            . . 8 . . . . . . . . . . . . . 8 . 8 . . . . . . . . . . . . . . . . . . . . . . . . . 8 . . . 8 . . . . . . . .
                            . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 8 . . . . . . 8 . . . .
                            . . 8 . 8 . . . . . . . . 8 8 . . . . . . . . . . . . . . . 8 . . . . . . . . . . . 8 . 8 8 8 . . . . . 8 8 8 . .
                            . . . . . . . . . . . . . 8 . 8 . . . . . . . . . . . . 8 8 . . . . . . . . . . . . 8 . 8 8 8 . . . . . . . . . .
                            . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . 8 8 . . . . . 8 . . . . . .
                            . . . . . . . 8 8 8 . . . 8 . . . . . . . . . . . . . . . 8 . 8 8 . . . . . . . . . . 8 8 . 8 8 . . . . . . . . .
                            . . 8 . . . . . 8 8 . . . 8 . . . . . . . . . . . . . . 8 8 . 8 . . . . . . . . . . . 8 . . 8 . . . 8 . . . . . .
                            . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 8 . 8 . . . . . . . . .
                            . . 8 . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . 8 . 8 . 8 . . . . . . .
                            . 8 . 8 . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 8 8 . . 8 . . . . . . . .
                            . . 8 8 . . . 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . 8 . . . 8 8 . . . . . .
                            . . . . . . 8 . 8 . . 8 . . . . . . . . . . . . . . . . 8 8 . . . . . . . . . . . . . 8 8 . 8 . . . . . . . . . .
                            . . . . . . 8 8 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . 8 . 8 . . . . . . . . . . .
                            . . . . 8 8 . . 8 . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . 8 . 8 . 8 8 . . . . . . . . . .
                            . . . . . . 8 . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . 8 . 8 . 8 . . . . . . . . . . . .
                            . . . . . . . 8 . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . 8 . . 8 . 8 . . . 8 . . . . . . . . .
                            . . . . . . . . 8 . . . . . . . . . 8 . . . . . . . . . . . . . . . . . 8 . . 8 8 . . . . 8 . . . . . . . . . . .
                            . . . . . . . 8 . . . . 8 8 . . . . . . . 8 . . . . . . . . 8 8 . . . . 8 . 8 . . . 8 . . . . . . . . . . . . . .
                            . 8 . . . . 8 . 8 . . . . 8 8 . . . . . . . . . . . . . . 8 . . . . . . . . . . . 8 8 . . . . . . . . . . . . . .
                            . . . . . . 8 . 8 8 . . 8 . . 8 . . . 8 . 8 8 . . . . 8 . 8 . . 8 . . . . . . . . . 8 8 . . . . . . . . . . . . .
                            . . . . 8 . . . . . . . . 8 . . . . . . 8 8 8 . . . . . . . . . . . . . . . . . 8 . . . 8 . . . . . . . . . . . .
                            . . . . . . . 8 . 8 8 8 . 8 8 . . 8 . . . 8 8 . 8 . . . . 8 . . . . 8 . . . . . . 8 8 8 8 . . . . . . . . . . . .
                            . . . . 8 . 8 8 8 . 8 8 . . 8 . . . . 8 8 8 . . . 8 . . . . . . . . 8 8 . . . . . . 8 . . . . . . . . . . . . . .
                            . . . . 8 . 8 8 8 . . . . 8 8 8 8 . . . . . . 8 . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . .
                            . . . . . . . 8 . . . 8 8 8 8 . 8 . . . 8 . . . 8 . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . 8 . 8 . . . . . . 8 8 . . . . . . . . . . . . . . 8 8 . 8 . . . . . . . . . . . . . . .
                            . . . . 8 8 . 8 . . . . . 8 . . . . . . . . 8 . . . . 8 . . . . . . . . 8 . 8 . . . . . . . . . . . . . . . . . .
                            . . . . . . 8 8 . . . . . 8 8 . . . . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . 8 . . . . . . . . . . . . 8 8 . . . . . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . e e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . e e e e . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e
                            """),
                        img("""
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . . .
                            8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . . . . .
                            8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 8 . . . .
                            . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . . . .
                            . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . 8 8 . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . 8 . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . 8 . 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . 8 . 8 8 . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . 8 . . . . . . . 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . 8 . . 8 . 8 . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . 8 . 8 8 . . . . 8 8 . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . 8 8 8 . 8 . . . . . 8 . . 8 . . . . . . . . . . . . . . . . . . . . . . . . . .
                            8 8 . 8 8 8 8 . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . 8 . . . 8 8 . . 8 8 . . . 8 . 8 8 . . 8 8 . . . . . . . . . . . . . . . . . . .
                            . . . 8 8 . . 8 . . . . . . . 8 8 . . 8 8 8 . . . . . . . . . . . . . . . . . . .
                            . . . 8 8 8 . . . . . . . . . 8 . . 8 . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . 8 . 8 . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . .
                            . . . . . . . 8 . . . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e
                            """),
                        img("""
                            e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e e
                            """)],
                    50,
                    False)
            else:
                # Sets the win state. After five seconds, if this
                # block is not called, the player loses.
                gamejam.win(True)
        game.on_update(on_on_update2)
        
@namespace
class SpriteKind2:
    Balloon = SpriteKind.create()
@namespace
class _balloondart:
    projectile: Sprite = None
    Dart: Sprite = None
    def main4():
        global Dart
        
        def on_a_pressed():
            global projectile
            projectile = sprites.create_projectile_from_sprite(img("""
                    . 5 .
                    . 5 .
                    . 2 .
                    . 2 .
                    . 2 .
                    . 2 .
                    4 2 4
                    4 2 4
                    4 2 4
                    4 2 4
                    4 2 4
                    4 2 4
                    4 2 4
                    4 2 4
                    4 2 4
                    """),
                Dart,
                0,
                -200)
        controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)
        
        
        def on_on_overlap3(sprite3, otherSprite3):
            sprite3.destroy(effects.confetti, 500)
            otherSprite3.destroy()
            music.pew_pew.play()
            info.change_score_by(1)
            if info.score() == 7:
                music.jump_up.play_until_done()
                # Sets the win state. After five seconds, if this
                # block is not called, the player loses.
                gamejam.win(True)
        sprites.on_overlap(SpriteKind.projectile, SpriteKind2.Balloon, on_on_overlap3)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("POP ALL THE", 500)
        # Splash instruction text for the player.
        gamejam.show_instruction("BALLOONS!", 500)
        scene.set_background_color(0xd)
        
        def on_create_renderable(t, c):
            t.fill_rect(7, 6, 148, 70, 0x5)
            t.fill_rect(9, 8, 144, 66, 0xe)
            t.fill_rect(11, 10, 140, 62, 0x9)
            t.fill_rect(13, 12, 136, 58, 0xd)
        scene.create_renderable(0, on_create_renderable)
        
        bImage = img("""
            . . . . . b 3 3 3 b . . . . . .
            . . . . b 3 3 3 3 3 b . . . . .
            . . . b 3 1 3 3 3 3 3 b . . . .
            . . . b 1 3 3 3 3 3 3 b . . . .
            . . b 3 3 3 3 3 3 3 3 3 b . . .
            . b 3 3 3 3 3 3 3 3 3 3 3 b . .
            . b 3 3 3 3 3 3 3 3 3 3 3 b . .
            . b 3 3 3 3 3 3 3 3 3 3 3 b . .
            . . b 3 3 3 3 3 3 3 3 3 b . . .
            . . . b 3 3 3 3 3 3 3 b . . . .
            . . . b 3 3 3 3 3 3 b . . . . .
            . . . . b 3 3 3 3 3 b . . . . .
            . . . . b 3 3 3 3 b . . . . . .
            . . . . . 3 3 3 3 . . . . . . .
            . . . . . . 3 3 . . . . . . . .
            . . . . . 3 3 3 3 . . . . . . .
            """)
        Balloon1 = sprites.create(bImage, SpriteKind2.Balloon)
        Balloon1.set_position(30, 30)
        Balloon2 = sprites.create(bImage.clone(), SpriteKind2.Balloon)
        Balloon2.image.replace(3, 5)
        Balloon2.set_position(60, 30)
        Balloon3 = sprites.create(bImage.clone(), SpriteKind2.Balloon)
        Balloon3.image.replace(3, 6)
        Balloon3.set_position(90, 30)
        Balloon4 = sprites.create(bImage.clone(), SpriteKind2.Balloon)
        Balloon4.image.replace(3, 8)
        Balloon4.set_position(120, 30)
        Balloon5 = sprites.create(bImage.clone(), SpriteKind2.Balloon)
        Balloon5.image.replace(3, 4)
        Balloon5.set_position(50, 60)
        Balloon6 = sprites.create(bImage.clone(), SpriteKind2.Balloon)
        Balloon6.image.replace(3, 2)
        Balloon6.set_position(80, 60)
        Balloon7 = sprites.create(bImage.clone(), SpriteKind2.Balloon)
        Balloon7.image.replace(3, 7)
        Balloon7.set_position(110, 60)
        Dart = sprites.create(img("""
                . . . . . . c . . . . .
                . . . . . . c . . . . .
                . . . . . c c . . . . .
                . . . . . c c . . . . .
                . . . . . c c . . . . .
                . . . . . c c . . . . .
                . . . . . c c . . . . .
                . . . . . c c . . . . .
                . . . . . c c . . . . .
                . . . . . c c . . . . .
                . . . . . c f . . . . .
                . . . . . c f . . . . .
                . . . 6 c c f c 6 . . .
                . . 6 c c c f c c 6 . .
                . 6 c c c c c f c c 6 .
                6 c c c 6 c 6 6 f c c 6
                """),
            SpriteKind.player)
        Dart.bottom = 120
        Dart.set_stay_in_screen(True)
        controller.move_sprite(Dart, 150, 0)
@namespace
class _brush:
    def main5():
        """
        
        A 5-second game where you brush all the gunk out of your teeth.
        
        """
        gunk: Sprite = None
        
        def on_on_overlap4(sprite4, otherSprite4):
            otherSprite4.destroy(effects.rings, 500)
            info.change_score_by(1)
            if info.score() == 4:
                # Sets the win state. After five seconds, if this
                # block is not called, the player loses.
                gamejam.win(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap4)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("BRUSH", 500)
        smile = img("""
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . b 1 1 1 1 1 1
            . . . . . . . . . . . . . 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 . . . . b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 b 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 . . b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1
            . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 b
            . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 b
            . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 b
            . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 b
            . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 b b
            . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 b .
            . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 b b .
            . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 b . .
            . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 b b . .
            . . . . . . . . . . . . . . . . . . b b 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b b b 1 1 b . . . .
            . . . . . . . . . . . . . . . . . . . b b 1 1 1 1 b b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b . . b b b . . . .
            . . . . . . . . . . . . . . . . . . . . b b 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . b b 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . b b 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . b b b b 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 b b . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . b 1 1 1 1 1 b b b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b b b 1 1 1 1 b b . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . b b 1 1 b b b f b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 b b f f b 1 1 1 b . . . b b b b b . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . b b b b f f f b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 b f f f b b b 1 b . b b b 1 1 1 b . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . b f f f f f f b b 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b b 1 1 1 1 1 1 1 1 1 b f f f f f b b b b 1 1 1 1 1 1 b . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . b b b b b f f f f f b b b 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b f b 1 1 1 1 1 1 1 1 1 b f f f f f f f b 1 1 1 1 1 1 1 . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . b 1 1 1 1 b f f f f f f f b b b b b b b b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b f b b b 1 1 1 b b b b b f f f f f f b 1 1 1 1 1 1 1 1 . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 b f f b b b b b f f f f f f b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b f f f f b b b b b f f f f f f f f f b b 1 1 1 1 1 1 1 . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 b b b b 1 1 1 b b b f f f f b b b b b b b b b b b b b b b b b b b b b b 1 b b b b b b b 1 1 1 1 1 1 b b b b b f f f f f f f f f f b b b b b f f f b 1 1 1 1 1 1 1 1 . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 b 1 1 1 1 1 1 1 b b b b b b b 1 1 1 b b f b b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 b b b b b b b b 1 1 b b b b b f f f f f b b b 1 1 1 b b b f b 1 1 1 1 1 1 . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 b b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 b b b 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 1 b f b 1 1 1 1 1 1 1 b b b f f b b 1 1 1 1 1 1 1 b b b 1 1 1 1 1 1 . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 b 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 b b b b 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . b b 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 b b 1 . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 b . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 . . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 . . . . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 . . . . . . . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 . . . . . . . . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 b . . . . . . . . . . . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 1 1 b b 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 . . . b . . . . . . . . . . . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . b 1 1 1 1 1 1 1 1 1 1 1 b 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
            """)
        
        def on_create_renderable2(u):
            u.draw_transparent_image(smile, 27, 32)
        scene.create_renderable(-1, on_create_renderable2)
        
        for i in range(4):
            gunk = sprites.create(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . 7 7 6 . . . . . . 7 6 . . . .
                    . 7 5 7 6 6 . . 7 7 7 6 . . . .
                    . 7 7 7 7 7 6 . 5 7 6 . . . . .
                    . . . . 7 7 7 . 7 7 . . . . . .
                    . . . . . 7 7 7 7 7 . 6 . . . .
                    . . 7 6 . 5 7 7 7 7 7 6 . . . .
                    . . 7 7 7 7 7 7 5 7 7 . . . . .
                    . . . . 7 7 7 7 7 7 7 . . . . .
                    . . . . 7 6 . . 7 7 7 7 . . . .
                    . . . 7 7 6 . . 7 7 7 7 7 6 . .
                    . . . 7 6 . . . . . 7 7 5 6 . .
                    . . 7 7 6 . . . . . . 7 7 6 . .
                    . . 7 6 . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                SpriteKind.food)
            gunk.set_position(randint(30, 130), randint(40, 80))
        brush = sprites.create(img("""
                . . . . . . . . 2 2 2 3 . . . .
                . . . . . . . 2 2 2 2 2 3 1 1 .
                . . . . . . . 2 2 2 2 2 3 1 b 1
                . . . . . . . 2 2 2 2 2 3 1 1 .
                . . . . . . . 2 2 2 2 2 3 b 1 1
                . . . . . . . 2 2 2 2 2 3 1 1 .
                . . . . . . . 2 2 2 2 2 3 1 b 1
                . . . . . . . . 2 2 2 2 . . . .
                . . . . . . . . 2 2 3 . . . . .
                . . . . . . . . 2 2 3 . . . . .
                . . . . . . . . 2 2 3 . . . . .
                . . . . . . . 2 2 2 3 . . . . .
                . . . . . . . 2 2 2 3 . . . . .
                . . . . . . . 2 2 3 . . . . . .
                . . . . . . . 2 2 3 . . . . . .
                . . . . . . 2 2 2 3 . . . . . .
                . . . . . . 2 2 2 3 . . . . . .
                . . . . . . 2 2 2 3 . . . . . .
                . . . . . . 2 2 2 3 . . . . . .
                . . . . . . 2 2 2 2 3 . . . . .
                . . . . . . 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 2 3 . . . . .
                . . . . . 2 2 2 2 3 . . . . . .
                . . . . . 2 2 2 2 3 . . . . . .
                . . . . . 2 2 2 2 3 . . . . . .
                . . . . . . 2 2 3 . . . . . . .
                """),
            SpriteKind.player)
        brush.set_position(5, 100)
        controller.move_sprite(brush)
@namespace
class SpriteKind2:
    tool = SpriteKind.create()
@namespace
class _chop:
    def main6():
        """
        
        Grab the axe and chop the tree twice before time is up!
        
        """
        treeY = 0
        treeX = 0
        axeY = 0
        axeX = 0
        materials = 0
        chopper: Sprite = None
        tree2: Sprite = None
        axe: Sprite = None
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("CHOP", 500)
        scene.set_background_color(6)
        axe = sprites.create(img("""
                . . . . . . . .
                . . e 2 2 1 . .
                . . e 2 2 1 . .
                . . e . . . . .
                . . e . . . . .
                . . e . . . . .
                . . e . . . . .
                . . e . . . . .
                """),
            SpriteKind2.tool)
        tree2 = sprites.create(img("""
            .
            """), SpriteKind.food)
        chopper = sprites.create(img("""
                . . . . . . 5 . 5 . . . . . . .
                . . . . . f 5 5 5 f f . . . . .
                . . . . f 1 5 2 5 1 6 f . . . .
                . . . f 1 6 6 6 6 6 1 6 f . . .
                . . . f 6 6 f f f f 6 1 f . . .
                . . . f 6 f f d d f f 6 f . . .
                . . f 6 f d f d d f d f 6 f . .
                . . f 6 f d 3 d d 3 d f 6 f . .
                . . f 6 6 f d d d d f 6 6 f . .
                . f 6 6 f 3 f f f f 3 f 6 6 f .
                . . f f d 3 5 3 3 5 3 d f f . .
                . . f d d f 3 5 5 3 f d d f . .
                . . . f f 3 3 3 3 3 3 f f . . .
                . . . f 3 3 5 3 3 5 3 3 f . . .
                . . . f f f f f f f f f f . . .
                . . . . . f f . . f f . . . . .
                """),
            SpriteKind.player)
        chopper.set_stay_in_screen(True)
        controller.move_sprite(chopper)
        materials = 0
        
        def on_on_overlap5(sprite5, otherSprite5):
            nonlocal materials
            tree2.set_image(img("""
                . . . . . . . . . . . . . . . . 8 6 . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . 6 6 8 8 8 6 7 8 8 6 . . . . . . . . . . . . . . .
                . . . . . . . . . . . 8 6 6 6 8 7 7 6 8 8 8 6 8 . . . . . . . . . . . .
                . . . . . . . . . . . . 8 6 8 7 7 7 7 6 7 7 6 8 . . . . . . . . . . . .
                . . . . . . . . . 6 8 8 6 6 7 7 7 7 7 7 6 6 8 8 . . . . . . . . . . . .
                . . . . . . . . 6 7 7 6 7 7 7 7 7 7 7 7 7 8 6 6 6 . . . . . . . . . . .
                . . . . . . . . . 6 7 7 6 6 6 7 7 6 7 6 6 6 8 6 8 . . . . . . . . . . .
                . . . . . . . . . . 8 6 6 6 6 7 6 6 7 6 7 7 6 8 8 . . . . . . . . . . .
                . . . . . . . . . 8 6 6 6 6 6 6 6 6 6 6 6 7 7 7 8 . . . . . . . . . . .
                . . . . . . . . 6 6 7 7 6 6 6 6 6 6 6 6 6 6 6 6 7 6 . . . . . . . . . .
                . . . . . . . 6 7 7 6 6 6 6 7 6 6 6 7 7 6 6 6 7 7 7 6 . . . . . . . . .
                . . . . . . 8 8 6 6 6 7 7 7 6 6 7 6 7 7 7 6 6 6 6 8 8 . . . . . . . . .
                . . . . . 6 7 7 6 6 7 7 7 6 6 7 7 6 7 7 7 7 6 6 6 7 6 8 . . . . . . . .
                . . . . 6 7 7 6 6 6 6 6 6 6 7 7 7 6 6 7 7 7 6 6 6 6 7 7 6 . . . . . . .
                . . . . . 8 6 6 7 7 7 6 6 6 7 7 6 6 6 7 6 6 7 7 7 7 6 7 7 6 . . . . . .
                . . . . . . 8 7 7 7 6 6 6 6 6 6 6 6 7 7 7 6 7 7 7 7 7 6 6 8 8 . . . . .
                . . . . 6 8 8 7 7 6 6 7 7 6 6 7 7 6 7 7 7 7 7 7 7 7 7 7 6 7 7 6 . . . .
                . . 8 8 6 6 6 6 6 6 7 7 7 6 7 7 7 7 7 7 7 7 7 7 7 6 6 6 6 6 7 7 8 . . .
                . 8 6 6 6 6 6 6 6 7 7 7 6 6 7 7 6 7 7 7 7 7 6 6 6 6 6 7 7 6 6 6 8 . . .
                . . 8 8 6 7 7 6 6 6 6 6 6 7 7 7 6 7 7 6 7 7 6 6 6 6 6 7 7 7 6 6 6 8 . .
                . . 8 6 7 7 6 6 7 7 6 6 6 6 6 6 6 6 6 6 6 6 6 6 7 7 7 6 6 6 6 6 6 8 . .
                8 8 6 6 6 6 6 7 7 7 6 6 6 6 7 6 6 6 6 6 6 7 7 6 6 7 7 7 6 6 6 6 8 . . .
                6 6 6 8 6 6 6 6 7 6 6 6 7 7 6 6 7 6 7 7 6 7 7 6 6 6 7 7 6 6 6 6 6 8 . .
                8 8 8 6 6 6 6 6 6 6 6 7 7 7 6 7 7 6 7 7 6 6 7 6 6 6 6 6 6 7 7 6 6 6 8 .
                . 8 6 6 6 8 8 6 6 6 6 6 7 6 6 7 7 6 7 7 6 6 6 6 6 6 7 7 6 6 6 6 6 6 6 8
                . 8 6 6 8 8 6 6 6 6 6 6 6 6 6 7 7 6 6 6 6 6 6 7 6 6 7 7 7 6 6 6 6 6 8 8
                . 6 6 8 8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 7 7 6 6 6 6 6 6 6 8 8 . .
                . . 8 8 6 6 6 8 6 6 6 6 6 6 6 6 6 6 6 7 7 6 6 7 7 7 6 6 6 6 6 6 8 . . .
                . . . 8 6 6 8 8 6 6 6 6 6 6 6 6 6 6 6 7 7 6 6 7 7 7 6 6 6 6 6 6 8 . . .
                . . . 8 6 8 8 6 6 6 8 6 6 6 6 6 6 6 6 7 6 6 6 6 6 6 6 6 6 8 8 8 . . . .
                . . . . 8 8 8 6 6 8 8 6 6 8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 8 . . . . . .
                . . . . . . 8 6 8 8 6 6 6 8 6 6 6 8 6 6 6 6 8 6 6 6 8 6 8 . . . . . . .
                . . . . . . 8 8 8 6 6 6 8 8 6 6 8 8 6 6 6 8 8 8 6 6 8 8 8 . . . . . . .
                . . . . . . . . 8 8 8 8 8 8 8 6 8 8 8 8 8 c e 8 6 8 . . . . . . . . . .
                . . . . . . . . . . . . . . e 8 8 e 8 8 . e c . 8 . . . . . . . . . . .
                . . . . . . . . . . . . . . . e e e e . . e . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . c e e f . c e . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . c e e f c e c . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . f e e f c e . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . f c e e e c . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . f f c e e c . . . . . . . . . . . . . . .
                """))
            x = 0
            y = 0
            if randint(0, 10) > 5:
                x = randint(90, 130)
            else:
                x = randint(30, 50)
            if randint(0, 10) > 5:
                y = randint(70, 90)
            else:
                y = randint(30, 50)
            tree2.set_position(x, y)
            otherSprite5.destroy()
            materials += 1
            chopper.set_image(img("""
                . . . . . . 5 . 5 . . . . . . .
                . . . . . f 5 5 5 f f . . . . .
                . . . . f 1 5 2 5 1 6 f . . . .
                . . . f 1 6 6 6 6 6 1 6 f . . .
                . . . f 6 6 f f f f 6 1 f . . .
                . . . f 6 f f d d f f 6 e 2 2 1
                . . f 6 f d f d d f d f e 2 2 1
                . . f 6 f d 3 d d 3 d f e f . .
                . . f 6 6 f d d d d f 6 e f . .
                . f 6 6 f 3 f f f f 3 f e 6 f .
                . . f f d 3 5 3 3 5 3 d e f . .
                . . f d d f 3 5 5 3 f d e f . .
                . . . f f 3 3 3 3 3 3 f f . . .
                . . . f 3 3 5 3 3 5 3 3 f . . .
                . . . f f f f f f f f f f . . .
                . . . . . f f . . f f . . . . .
                """))
            chopper.say("An Axe!", 500)
        sprites.on_overlap(SpriteKind.player, SpriteKind2.tool, on_on_overlap5)
        
        
        def on_left_pressed():
            if materials >= 1:
                chopper.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . 5 . 5 . . . . . .
                    . . . . . . f 5 5 5 f . . . . .
                    . . . . . f 6 2 5 5 6 f . . . .
                    . . . . f 6 6 6 6 1 6 6 f . . .
                    . . . . f 6 6 6 6 6 1 6 f . . .
                    1 2 2 e f d f d 6 6 6 1 f . . .
                    1 2 2 e f d f d 6 6 6 6 f f . .
                    . . . e f d 3 d d 6 6 6 f 6 f .
                    . . . e . f d d d f f 6 f f . .
                    . . . e f f f f 3 3 f f 6 6 f .
                    . . . e d d d d d d f f f f . .
                    . . . e d d d d d f 3 f . . . .
                    . . . . f f f f f d 5 3 f . . .
                    . . . . . f f f 3 3 f f . . . .
                    . . . . . f f f f f f f . . . .
                    """))
            else:
                chopper.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . 5 . 5 . . . . . .
                    . . . . . . f 5 5 5 f . . . . .
                    . . . . . f 6 2 5 5 6 f . . . .
                    . . . . f 6 6 6 6 1 6 6 f . . .
                    . . . . f 6 6 6 6 6 1 6 f . . .
                    . . . . f d f d 6 6 6 1 f . . .
                    . . . . f d f d 6 6 6 6 f f . .
                    . . . . f d 3 d d 6 6 6 f 6 f .
                    . . . . . f d d d f f 6 f f . .
                    . . . . . . f f 3 3 f f 6 6 f .
                    . . . . . f d d d d f f f f . .
                    . . . . . f d d d f 3 f . . . .
                    . . . . . . f f f d 5 3 f . . .
                    . . . . . f f f 3 3 f f . . . .
                    . . . . . f f f f f f f . . . .
                    """))
        controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)
        
        
        def on_on_overlap6(sprite6, otherSprite6):
            nonlocal treeX, treeY, materials
            if materials == 1:
                if treeX < 90:
                    treeX = randint(90, 130)
                else:
                    treeX = randint(30, 50)
                if treeY < 70:
                    treeY = randint(70, 90)
                else:
                    treeY = randint(30, 50)
                tree2.set_position(treeX, treeY)
                tree2.set_image(img("""
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . b b b b . . . . . . . . . .
                    . . . . . . . . b b d d d d b b . . . . . . . .
                    . . . . . . . b d d b b b b d d b . . . . . . .
                    . . . . . . b d b b d d d d b b d b . . . . . .
                    . . . . . b d b b d b b b b d b b d b . . . . .
                    . . . . . b d b d b d d d d b d b d b . . . . .
                    . . . . . c d b b d b b b b d b b d c . . . . .
                    . . . . . c b d b b d d d d b b d b c . . . . .
                    . . . . . e f b d d b b b b d d b c e . . . . .
                    . . . . . e e f f b d d d d b c c e e . . . . .
                    . . . . . e e e e f f c c c c e e e . . . . . .
                    . . . . . c e e e e e e e e e e e e . . . . . .
                    . . . . . c e e e e e e e e e e e e . . . . . .
                    . . . . . f e e e e e e e e e e e e . . . . . .
                    . . . . . c c e e e e e e e e e e e . . . . . .
                    . . . . . . f e e e e e e e e e e e . . . . . .
                    . . . . . 6 f c e e e e e e e e e e 6 . . . . .
                    . . . . 6 7 7 6 e e e e e e e e e 6 7 6 . . . .
                    . . . 6 7 7 7 6 6 6 e e e e 6 6 6 6 7 7 6 . . .
                    . . 6 7 7 6 8 e 6 7 7 6 6 7 7 7 6 6 7 7 7 6 . .
                    . . . 6 6 8 e e 7 7 6 8 8 6 7 7 8 8 6 6 6 . . .
                    . . . . . . e e 7 7 e e e e 7 7 e c e e . . . .
                    . . . . . . e e 6 e e e e e e 6 e e f . . . . .
                    . . . . . . e e e e e e e e e e e e f . . . . .
                    . . . . . . e e e e e e e e e e e e f . . . . .
                    . . . . . . e e e e e e e e e e e c f . . . . .
                    . . . . . . c e e e e e e e e e e c f . . . . .
                    . . . . . . c e e e e e e e e e e f f . . . . .
                    . . . . . . f e e e e e e e e e e f e . . . . .
                    . . . . . 6 f e e e e e e e e e e f 6 . . . . .
                    . . . . 6 7 7 6 e e e e e e e e e 6 7 6 . . . .
                    . . . 6 7 7 7 6 6 6 e e e e 6 6 6 7 7 7 6 . . .
                    . . 6 7 7 6 e e 6 7 7 7 7 7 7 7 6 6 7 7 7 6 . .
                    . . . 6 6 8 e e 7 7 6 8 8 6 7 7 8 8 6 6 6 . . .
                    . . . . . . e e 7 7 e e e e 6 7 e e . . . . . .
                    . . . . . . e e 6 e e e e e e 6 c e . . . . . .
                    . . . . . . e e f e e e e e e e c e . . . . . .
                    . . . . . . e e c e e e e e e e c e . . . . . .
                    . . . . . . e e c e e e e e e e f e . . . . . .
                    . . . . . . e e c e e e e e e e f e . . . . . .
                    . . . . . . e e e e e e e e e e f e . . . . . .
                    . . . . . . e e e e e e e e e e c e . . . . . .
                    . . . . . 6 e e e e e e e e e e c e 6 . . . . .
                    . . . . 6 7 7 6 e e e e e e e e e 6 7 6 . . . .
                    . . . 6 7 7 6 6 6 6 e e e e 6 7 6 6 7 7 6 . . .
                    . . 6 7 7 6 e e 7 7 7 7 7 7 7 7 6 6 7 7 7 6 . .
                    . . . 6 6 8 c e 7 7 6 8 8 6 7 7 8 8 6 6 6 . . .
                    . . . . . . c e 7 7 e e e e 6 7 e e . . . . . .
                    . . . . . . c e 6 e e e e e e 6 e e . . . . . .
                    """))
                materials += 1
                chopper.say("One Chop!", 500)
            elif materials == 2:
                materials += 1
                tree2.set_image(img("""
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . b b b b . . . . . . . . . .
                    . . . . . . . . b b d d d d b b . . . . . . . .
                    . . . . . . . b d d b b b b d d b . . . . . . .
                    . . . . . . b d b b d d d d b b d b . . . . . .
                    . . . . . b d b b d b b b b d b b d b . . . . .
                    . . . . . b d b d b d d d d b d b d b . . . . .
                    . . . . . c d b b d b b b b d b b d c . . . . .
                    . . . . . c b d b b d d d d b b d b c . . . . .
                    . . . . . e f b d d b b b b d d b c e . . . . .
                    . . . . . e e f f b d d d d b c c e e . . . . .
                    . . . . . e e e e f f c c c c e e e . . . . . .
                    . . . . . c e e e e e e e e e e e e . . . . . .
                    . . . . . c e e e e e e e e e e e e . . . . . .
                    . . . . . f e e e e e e e e e e e e . . . . . .
                    . . . . . c c e e e e e e e e e e e . . . . . .
                    . . . . . . f e e e e e e e e e e e . . . . . .
                    . . . . . 6 f c e e e e e e e e e e 6 . . . . .
                    . . . . 6 7 7 6 e e e e e e e e e 6 7 6 . . . .
                    . . . 6 7 7 7 6 6 6 e e e e 6 6 6 6 7 7 6 . . .
                    . . 6 7 7 6 8 e 6 7 7 6 6 7 7 7 6 6 7 7 7 6 . .
                    . . . 6 6 8 e e 7 7 6 8 8 6 7 7 8 8 6 6 6 . . .
                    . . . . . . e e 7 7 e e e e 7 7 e c e e . . . .
                    . . . . . . e e 6 e e e e e e 6 e e f . . . . .
                    """))
                # Sets the win state. After five seconds, if this
                # block is not called, the player loses.
                gamejam.win(True)
                chopper.say("Two Chops!", 500)
                music.play_melody("C D E F G A B C5 ", 400)
        sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap6)
        
        
        def on_right_pressed():
            if materials >= 1:
                chopper.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . 5 . 5 . . . . . . .
                    . . . . . f 5 5 5 f . . . . . .
                    . . . . f 6 5 5 2 6 f . . . . .
                    . . . f 6 6 1 6 6 6 6 f . . . .
                    . . . f 6 1 6 6 6 6 6 f . . . .
                    . . . f 1 6 6 6 d f d f e 2 2 1
                    . . f f 6 6 6 6 d f d f e 2 2 1
                    . f 6 f 6 6 6 d d 3 d f e . . .
                    . . f f 6 f f d d d f . e . . .
                    . f 6 6 f f 3 3 f f f f e . . .
                    . . f f f f d d d d d f e . . .
                    . . . . f 3 f d d d d f e . . .
                    . . . f 3 5 d f f f f f . . . .
                    . . . . f f 3 3 f f f . . . . .
                    . . . . f f f f f f f . . . . .
                    """))
            else:
                chopper.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . 5 . 5 . . . . . . .
                    . . . . . f 5 5 5 f . . . . . .
                    . . . . f 6 5 5 2 6 f . . . . .
                    . . . f 6 6 1 6 6 6 6 f . . . .
                    . . . f 6 1 6 6 6 6 6 f . . . .
                    . . . f 1 6 6 6 d f d f . . . .
                    . . f f 6 6 6 6 d f d f . . . .
                    . f 6 f 6 6 6 d d 3 d f . . . .
                    . . f f 6 f f d d d f . . . . .
                    . f 6 6 f f 3 3 f f . . . . . .
                    . . f f f f d d d d f . . . . .
                    . . . . f 3 f d d d f . . . . .
                    . . . f 3 5 d f f f . . . . . .
                    . . . . f f 3 3 f f f . . . . .
                    . . . . f f f f f f f . . . . .
                    """))
        controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)
        
        
        def on_down_pressed():
            if materials >= 1:
                chopper.set_image(img("""
                    . . . . . . 5 . 5 . . . . . . .
                    . . . . . f 5 5 5 f f . . . . .
                    . . . . f 1 5 2 5 1 6 f . . . .
                    . . . f 1 6 6 6 6 6 1 6 f . . .
                    . . . f 6 6 f f f f 6 1 f . . .
                    . . . f 6 f f d d f f 6 e 2 2 1
                    . . f 6 f d f d d f d f e 2 2 1
                    . . f 6 f d 3 d d 3 d f e f . .
                    . . f 6 6 f d d d d f 6 e f . .
                    . f 6 6 f 3 f f f f 3 f e 6 f .
                    . . f f d 3 5 3 3 5 3 d e f . .
                    . . f d d f 3 5 5 3 f d e f . .
                    . . . f f 3 3 3 3 3 3 f f . . .
                    . . . f 3 3 5 3 3 5 3 3 f . . .
                    . . . f f f f f f f f f f . . .
                    . . . . . f f . . f f . . . . .
                    """))
            else:
                chopper.set_image(img("""
                    . . . . . . 5 . 5 . . . . . . .
                    . . . . . f 5 5 5 f f . . . . .
                    . . . . f 1 5 2 5 1 6 f . . . .
                    . . . f 1 6 6 6 6 6 1 6 f . . .
                    . . . f 6 6 f f f f 6 1 f . . .
                    . . . f 6 f f d d f f 6 f . . .
                    . . f 6 f d f d d f d f 6 f . .
                    . . f 6 f d 3 d d 3 d f 6 f . .
                    . . f 6 6 f d d d d f 6 6 f . .
                    . f 6 6 f 3 f f f f 3 f 6 6 f .
                    . . f f d 3 5 3 3 5 3 d f f . .
                    . . f d d f 3 5 5 3 f d d f . .
                    . . . f f 3 3 3 3 3 3 f f . . .
                    . . . f 3 3 5 3 3 5 3 3 f . . .
                    . . . f f f f f f f f f f . . .
                    . . . . . f f . . f f . . . . .
                    """))
        controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)
        
        
        def on_up_pressed():
            if materials >= 1:
                chopper.set_image(img("""
                    . . . . . . 5 5 . . . . . . . .
                    . . . . f 5 5 5 5 f . . . . . .
                    . . . f 6 6 6 6 6 6 f . . . . .
                    . . f 6 1 1 1 6 1 6 6 f . . . .
                    . . f 6 6 6 6 6 6 6 6 f . . . .
                    . . f 6 6 6 6 6 6 6 6 f e 2 2 1
                    . . f 6 6 6 6 6 6 6 6 f e 2 2 1
                    . f f 6 6 6 6 6 6 6 6 f f . . .
                    f 6 6 6 f 6 6 6 6 f 6 6 6 f . .
                    . f f f 3 f f f f 3 f f f . . .
                    . . f d 5 3 3 3 3 5 d f e . . .
                    . f d d f 3 3 3 3 f d d e . . .
                    . . f f f 5 3 3 5 f f f . . . .
                    . . . f 3 3 5 5 3 3 f . . . . .
                    . . . f 3 3 3 3 3 3 f . . . . .
                    . . . . f f f f f f . . . . . .
                    """))
            else:
                chopper.set_image(img("""
                    . . . . . . . 5 5 . . . . . . .
                    . . . . . f 5 5 5 5 f . . . . .
                    . . . . f 6 6 6 6 6 6 f . . . .
                    . . . f 6 1 1 1 6 1 6 6 f . . .
                    . . . f 6 6 6 6 6 6 6 6 f . . .
                    . . . f 6 6 6 6 6 6 6 6 f . . .
                    . . . f 6 6 6 6 6 6 6 6 f . . .
                    . . f f 6 6 6 6 6 6 6 6 f f . .
                    . f 6 6 6 f 6 6 6 6 f 6 6 6 f .
                    . . f f f 3 f f f f 3 f f f . .
                    . . . f d 5 3 3 3 3 5 d f . . .
                    . . f d d f 3 3 3 3 f d d f . .
                    . . . f f f 5 3 3 5 f f f . . .
                    . . . . f 3 3 5 5 3 3 f . . . .
                    . . . . f 3 3 3 3 3 3 f . . . .
                    . . . . . f f f f f f . . . . .
                    """))
        controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)
        
        # The axe will show up near the border of the screen.
        def setAxeLocation():
            nonlocal axeX, axeY
            if randint(0, 10) > 5:
                axeX = randint(10, 30)
            else:
                axeX = randint(130, 150)
            if randint(0, 10) > 5:
                axeY = randint(10, 30)
            else:
                axeY = randint(90, 110)
            axe.set_position(axeX, axeY)
        setAxeLocation()
@namespace
class _chop2:
    def main7():
        projectile2: Sprite = None
        
        def on_on_overlap7(sprite7, otherSprite7):
            otherSprite7.destroy(effects.spray, 500)
            info.change_score_by(1)
            # Sets the win state. After five seconds, if this
            # block is not called, the player loses.
            gamejam.win(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap7)
        
        """
        
        A demo game: chop the trees to win. Ensure that you're calling the "win game" block somewhere in the code.
        
        """
        info.set_score(0)
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("chop", 500)
        scene.set_background_color(7)
        person2 = sprites.create(img("""
                . . . . f f f f . . . . .
                . . f f f f f f f f . . .
                . f f f f f f c f f f . .
                f f f f f f c c f f f c .
                f f f c f f f f f f f c .
                c c c f f f e e f f c c .
                f f f f f e e f f c c f .
                f f f b f e e f b f f f .
                . f 4 1 f 4 4 f 1 4 f . .
                . f e 4 4 4 4 4 4 e f . .
                . f f f e e e e f f f . .
                f e f b 7 7 7 7 b f e f .
                e 4 f 7 7 7 7 7 7 f 4 e .
                e e f 6 6 6 6 6 6 f e e .
                . . . f f f f f f . . . .
                . . . f f . . f f . . . .
                """),
            SpriteKind.player)
        controller.move_sprite(person2)
        
        def on_update_interval2():
            nonlocal projectile2
            projectile2 = sprites.create_projectile_from_side(img("""
                    . . . . . . . . . . . . . . . . . . . . . . . .
                    . . . . . . . . . . b b b b . . . . . . . . . .
                    . . . . . . . . b b d d d d b b . . . . . . . .
                    . . . . . . . b d d b b b b d d b . . . . . . .
                    . . . . . . b d b b d d d d b b d b . . . . . .
                    . . . . . b d b b d b b b b d b b d b . . . . .
                    . . . . . b d b d b d d d d b d b d b . . . . .
                    . . . . . c d b b d b b b b d b b d c . . . . .
                    . . . . . c b d b b d d d d b b d b c . . . . .
                    . . . . . e f b d d b b b b d d b c e . . . . .
                    . . . . . e e f f b d d d d b c c e e . . . . .
                    . . . . . e e e e f f c c c c e e e . . . . . .
                    . . . . . c e e e e e e e e e e e e . . . . . .
                    . . . . . c e e e e e e e e e e e e . . . . . .
                    . . . . . f e e e e e e e e e e e e . . . . . .
                    . . . . . c c e e e e e e e e e e e . . . . . .
                    . . . . . . f e e e e e e e e e e e . . . . . .
                    . . . . . 6 f c e e e e e e e e e e 6 . . . . .
                    . . . . 6 7 7 6 e e e e e e e e e 6 7 6 . . . .
                    . . . 6 7 7 7 6 6 6 e e e e 6 6 6 6 7 7 6 . . .
                    . . 6 7 7 6 8 e 6 7 7 6 6 7 7 7 6 6 7 7 7 6 . .
                    . . . 6 6 8 e e 7 7 6 8 8 6 7 7 8 8 6 6 6 . . .
                    . . . . . . e e 7 7 e e e e 7 7 e c e e . . . .
                    . . . . . . e e 6 e e e e e e 6 e e f . . . . .
                    """),
                randint(0, 100),
                randint(0, 99))
        game.on_update_interval(500, on_update_interval2)
        
@namespace
class _conch:
    def main8():
        Conch: Sprite = None
        
        def on_on_overlap8(sprite8, otherSprite8):
            music.ba_ding.play()
            Conch.set_position(randint(50, 160), 112)
            info.change_score_by(1)
            if info.score() >= 5:
                game.over(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap8)
        
        
        def on_countdown_end():
            game.over(False)
        info.on_countdown_end(on_countdown_end)
        
        info.set_score(0)
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("GRAB SHELLS!", 500)
        DiverJoe = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . f f . . . . . . . . 4 . 4 . .
                . 4 f f . . . . . . . . 4 4 4 .
                4 . f f f . 5 c 5 c 5 4 4 4 . .
                f f . f f f 5 c 5 c 5 b 9 9 . .
                f f f . f f c c c c c f d c . .
                4 f f f . f 5 c 5 c 5 b d c c .
                4 . f f f f 5 c 5 c 5 f f f f d
                4 . . f f f f c c f f f . f f d
                4 . . . . . . b b . f f f . . .
                . . . . . . . . . . . f f f d d
                . . . . . . . . . . . . f f f d
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind.player)
        controller.move_sprite(DiverJoe)
        DiverJoe.set_position(15, 12)
        DiverJoe.set_stay_in_screen(True)
        scene.set_tile_map(img("""
            8 8 8 8 8 8 8 8 8 8
            8 8 8 8 8 8 8 8 8 8
            8 8 8 8 8 8 8 8 8 8
            8 e 8 8 8 8 8 8 8 8
            e e 8 8 8 8 8 8 e 8
            e e e 8 8 8 8 e 8 8
            e e e 8 8 8 e e e 8
            7 e 7 8 7 8 e 7 e 7
            """))
        Conch = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . c . . .
                . . . . . . . . . . . c a . . .
                . . . . . . . . . . c a c . . .
                . . . . . . . . c c c b c . . .
                . . . . . . . c b a a c c . . .
                . . . . . . c c c c c b c . . .
                . . . . . c a c a a c a c . . .
                . . . . c a a b c a c a c . . .
                . . . c a c c c c a c c c . . .
                . . a a b a a a a a b a c . . .
                . c c c c c c c c c a c c c . .
                """),
            SpriteKind.food)
        Conch.set_stay_in_screen(True)
        Conch.set_position(randint(0, 160), 112)
        
        def on_on_update3():
            if DiverJoe.vx < 0:
                DiverJoe.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . 4 . 4 . . . . . . . . f f .
                    . 4 4 4 . . . . . . . . f f 4 .
                    . . 4 4 4 5 c 5 c 5 . f f f . 4
                    . . 9 9 b 5 c 5 c 5 f f f . f f
                    . . c d f c c c c c f f . f f f
                    . c c d b 5 c 5 c 5 f . f f f 4
                    d f f f f 5 c 5 c 5 f f f f . 4
                    d f f . f f f c c f f f f . . 4
                    . . . f f f . b b . . . . . . 4
                    d d f f f . . . . . . . . . . .
                    d f f f . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """))
            elif DiverJoe.vy < 0:
                DiverJoe.set_image(img("""
                    . . d d . . 4 4 4 4 . . d d . .
                    . . d d . . . 4 4 4 4 . d d . .
                    . . f f . . 4 4 4 4 . . f f . .
                    . . f f . . . b 4 b . . f f . .
                    . . f f f f 5 5 c 5 5 f f f . .
                    . . . . f f c c c c c f f . . .
                    . . . . . f 5 5 c 5 5 f . . . .
                    . . . . . . 5 5 c 5 5 . . . . .
                    . . . . . . c c c c c . . . . .
                    . . . . . . f 5 c 5 f . . . . .
                    . . . . . f f f f f f . . . . .
                    . . . . . f f . . f f . . . . .
                    . . . . f f . . . . f f . . . .
                    . . . . f 4 . . . . 4 f . . . .
                    . . . . 4 4 . . . . 4 4 . . . .
                    . . . 4 4 . . . . . . 4 4 . . .
                    """))
            elif DiverJoe.vy > 0:
                DiverJoe.set_image(img("""
                    . . . 4 4 . . . . . . 4 4 . . .
                    . . . . 4 4 . . . . 4 4 . . . .
                    . . . . f 4 . . . . 4 f . . . .
                    . . . . f f . . . . f f . . . .
                    . . . . . f f . . f f . . . . .
                    . . . . . f f f f f f . . . . .
                    . . . . . . f 5 c 5 f . . . . .
                    . . . . . . c c c c c . . . . .
                    . . . . . . 5 5 c 5 5 . . . . .
                    . . . . . f 5 5 c 5 5 f . . . .
                    . . . . f f c c c c c f f . . .
                    . . . f f f 5 5 c 5 5 f f f . .
                    . . . f f . . b 4 b . . f f . .
                    . . . f f . 4 4 4 4 . . f f . .
                    . . . d d . . 4 4 4 4 . d d . .
                    . . . d d . 4 4 4 4 . . d d . .
                    """))
            else:
                DiverJoe.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . f f . . . . . . . . 4 . 4 . .
                    . 4 f f . . . . . . . . 4 4 4 .
                    4 . f f f . 5 c 5 c 5 4 4 4 . .
                    f f . f f f 5 c 5 c 5 b 9 9 . .
                    f f f . f f c c c c c f d c . .
                    4 f f f . f 5 c 5 c 5 b d c c .
                    4 . f f f f 5 c 5 c 5 f f f f d
                    4 . . f f f f c c f f f . f f d
                    4 . . . . . . b b . f f f . . .
                    . . . . . . . . . . . f f f d d
                    . . . . . . . . . . . . f f f d
                    . . . . . . . . . . . . . . . .
                    """))
        game.on_update(on_on_update3)
        
@namespace
class _crossroad:
    def main9():
        projectile3: Sprite = None
        vehicle = 0
        crossy: Sprite = None
        
        def on_on_overlap9(sprite9, otherSprite9):
            otherSprite9.destroy()
            # Sets the win state. After five seconds, if this
            # block is not called, the player loses.
            gamejam.win(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap9)
        
        
        def on_on_overlap10(sprite10, otherSprite10):
            crossy.destroy(effects.spray, 500)
            # Sets the win state. After five seconds, if this
            # block is not called, the player loses.
            gamejam.win(False)
        sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap10)
        
        """
        
        A 5-second game where the goal is to safely cross the road and get the food
        
        """
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("CROSS", 500)
        crossy = sprites.create(img("""
                . . 4 4 4 . . . . 4 4 4 . . . .
                . 4 5 5 5 e . . e 5 5 5 4 . . .
                4 5 5 5 5 5 e e 5 5 5 5 5 4 . .
                4 5 5 4 4 5 5 5 5 4 4 5 5 4 . .
                e 5 4 4 5 5 5 5 5 5 4 4 5 e . .
                . e e 5 5 5 5 5 5 5 5 e e . . .
                . . e 5 f 5 5 5 5 f 5 e . . . .
                . . f 5 5 5 4 4 5 5 5 f . . f f
                . . f 4 5 5 f f 5 5 6 f . f 5 f
                . . . f 6 6 6 6 6 6 4 4 f 5 5 f
                . . . f 4 5 5 5 5 5 5 4 4 5 f .
                . . . f 5 5 5 5 5 4 5 5 f f . .
                . . . f 5 f f f 5 f f 5 f . . .
                . . . f f . . f f . . f f . . .
                """),
            SpriteKind.player)
        crossy.set_stay_in_screen(True)
        crossy.set_position(0, 60)
        controller.move_sprite(crossy)
        goal = sprites.create(img("""
                . . 2 2 b b b b b . . . . . . .
                . 2 b 4 4 4 4 4 4 b . . . . . .
                2 2 4 4 4 4 d d 4 4 b . . . . .
                2 b 4 4 4 4 4 4 d 4 b . . . . .
                2 b 4 4 4 4 4 4 4 d 4 b . . . .
                2 b 4 4 4 4 4 4 4 4 4 b . . . .
                2 b 4 4 4 4 4 4 4 4 4 e . . . .
                2 2 b 4 4 4 4 4 4 4 b e . . . .
                . 2 b b b 4 4 4 b b b e . . . .
                . . e b b b b b b b e e . . . .
                . . . e e b 4 4 b e e e b . . .
                . . . . . e e e e e e b d b b .
                . . . . . . . . . . . b 1 1 1 b
                . . . . . . . . . . . c 1 d d b
                . . . . . . . . . . . c 1 b c .
                . . . . . . . . . . . . c c . .
                """),
            SpriteKind.food)
        goal.set_position(150, 60)
        
        def on_update_interval3():
            nonlocal vehicle, projectile3
            vehicle = randint(1, 3)
            if vehicle == 1:
                projectile3 = sprites.create_projectile_from_side(img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . . 2 2 2 2 2 2 . . . .
                        . . . . . 2 2 4 4 2 2 2 2 . . .
                        . . . . . c 4 2 2 2 2 2 c . . .
                        . . . . 2 c 4 2 2 2 2 2 c 2 . .
                        . . . e 2 c 4 2 2 2 2 2 c 2 e .
                        . . . f 2 c 4 2 2 2 2 2 c 2 f .
                        . . . f e c 2 2 2 2 2 2 c e f .
                        . . . f 2 c 2 b b b b 2 c 2 f .
                        . . . e 2 2 b c c c c b 2 2 e .
                        . . . e e b c c c c c c b e e .
                        . . . f e 4 4 4 4 4 4 4 4 e f .
                        . . . f e d 2 2 2 2 2 2 d e f .
                        . . . . 2 d d 2 2 2 2 d d 2 f .
                        . . . . f 2 d 2 2 2 2 d 2 f . .
                        . . . . . e 2 2 2 2 2 2 e . . .
                        """),
                    0,
                    60)
                projectile3.x = 40
            elif vehicle == 2:
                projectile3 = sprites.create_projectile_from_side(img("""
                        . . . . . . 8 8 c c 8 8 . . . .
                        . . . . . 8 6 6 6 6 6 6 8 . . .
                        . . . . 6 c 6 6 6 6 6 6 c 6 . .
                        . . . 8 6 c 9 6 6 6 6 6 c 6 8 .
                        . . . f 6 6 9 6 6 6 6 6 c 6 f .
                        . . . f 6 6 9 6 6 6 6 6 6 6 f .
                        . . . f 6 6 9 6 6 6 6 6 6 6 f .
                        . . . f 6 c 6 9 9 6 6 6 c 6 f .
                        . . . 8 6 c 8 c c c c 8 c 6 8 .
                        . . . 8 6 8 c b b b b c 8 6 8 .
                        . . . 8 6 8 b b b b b b 8 6 8 .
                        . . . 8 8 8 8 8 8 8 8 8 8 8 8 .
                        . . . f 8 d 8 8 8 8 8 8 d 8 f .
                        . . . f 8 6 d 8 8 8 8 d 6 8 f .
                        . . . f f 8 8 8 8 8 8 8 8 f f .
                        . . . . f f . . . . . . f f . .
                        """),
                    0,
                    -80)
                projectile3.x = 75
            else:
                projectile3 = sprites.create_projectile_from_side(img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . . 3 3 3 3 3 3 . . . .
                        . . . . . 3 3 d d 3 3 3 3 . . .
                        . . . . . c d 3 3 3 3 3 c . . .
                        . . . . 3 c d 3 3 3 3 3 c 3 . .
                        . . . a 3 c d 3 3 3 3 3 c 3 a .
                        . . . f 3 c d 3 3 3 3 3 c 3 f .
                        . . . f a c 3 3 3 3 3 3 c a f .
                        . . . f 3 c 3 b b b b 3 c 3 f .
                        . . . a 3 3 b c c c c b 3 3 a .
                        . . . a a b c c c c c c b a a .
                        . . . f a d d d d d d d d a f .
                        . . . f a d 3 3 3 3 3 3 d a f .
                        . . . . 3 d d 3 3 3 3 d d 3 f .
                        . . . . f 3 d 3 3 3 3 d 3 f . .
                        . . . . . a 3 3 3 3 3 3 a . . .
                        """),
                    0,
                    43)
                projectile3.x = 110
        game.on_update_interval(500, on_update_interval3)
        
@namespace
class SpriteKind2:
    UI = SpriteKind.create()
    Button = SpriteKind.create()
@namespace
class _date:
    velocity = 0
    velMult = 0
    senpaiNoo: Sprite = None
    cursor: Sprite = None
    no: Sprite = None
    yes: Sprite = None
    def main10():
        global velMult, yes, no, cursor
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        music.jump_up.play()
        scene.set_background_color(12)
        gamejam.show_instruction("GO ON A DATE", 700)
        velMult = 15
        senpai = sprites.create(img("""
                . . . . . . . . . . . . . . . . . . . . . d d . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . d d d d . . . . d d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . d d d d . . . . d d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . d . d . . d d d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . d . d d d d d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . d . d d d d . d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . d d d d d d d . d d . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . d . d d d d d . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . d d d d d . d d . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . d d d d d . d d d . d d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . d d d d d d . d . d . d d d d d . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . d . d . d d d . d . d d d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . d d d . d d d d . d . d d d d . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . d d d d d d d d d d d . d d . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . d d d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . d d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . d d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . d f f f f f f f d d . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . f f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . f f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . d d d d d d d d d d f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . d d d d d d d d d d d d d d f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . d d d d d d d d d d d d d d d d d f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . d d d d d d d d d d d d d d d d d d f f f f . . . . . . . . . . . . . . . . . . . . . .
                . . . . . d d d d d d d d d d d b c d d d d d d d f f f f . . . . . . . . . . . . . . . . . . . . .
                . . . . d d d b b d d d d d d d c c d d d d d d d d f f f . . . . . . . . . . . . . . . . . . . . .
                . . . . d d d c b d d d d d d d d d c c c d d d d d f f f . . . . . . . . . . . . . . . . . . . . .
                . . . d d d c d d d d d d d d d d d d d d c c c c d d f f f . . . . . . . . . . . . . . . . . . . .
                . . . d c c d d d d d d d d d d d d d d d d d d d d d f f f . . . . . . . . . . . . . . . . . . . .
                . . . d d d d d d d d d d d d d b b b c c c c c b d d f f f f f f f f f f f . . . . . . . . . . . .
                . . d d d b c c c d d d d d d d d d c f f f d d c b d f f f f 8 8 8 8 8 f 8 f . . . . . . . . . . .
                . . d d b c f f d c d d d d d d d c b f f f d d d c d f f f f 8 8 8 8 8 f 8 8 f . . . . . . . . . .
                . . d d c b f f d d d d 3 3 d d d d d 1 1 d d d 1 d d f f f f 8 5 5 5 5 f 8 8 8 f . . . . . . . . .
                . . d d d d 1 1 d 3 d 3 3 3 d d d d b d 3 3 d 3 3 d d f f f f 8 5 f f 5 f 8 8 8 8 f . . . . . . . .
                . . d d d d 3 3 d 3 3 d d d 3 d d d 3 3 d 3 3 d 3 d d f f f f 8 5 f f 5 f 8 8 8 8 8 f . . . . . . .
                . . d 3 3 3 d 3 3 d 3 d d d d 3 d d 3 3 3 d 3 3 d 3 d f f f f 8 5 5 5 5 f 8 8 8 8 8 8 f . . . . . .
                . . d 3 3 3 d d 3 d d d d d d d d d d d 3 d d 3 d d d f f f 8 8 8 8 8 8 f 8 f 8 8 8 8 8 f . . . . .
                . . . d 3 d 3 d 3 3 d d d d d d d d d d d d d d d d f f f f 8 8 8 8 8 8 f 8 f f 8 8 8 8 8 f . . . .
                . . . d d d d d d d d d d d d d d d d d d d d d d f f f f f f f f f 8 8 f 8 f f f 8 8 8 8 8 f . . .
                . . . . d d d d d c d d b d d d c d d d d d d d d f f f f 8 8 8 8 f f f f 8 f f f 8 8 8 8 8 8 f . .
                . . . . . d d d d d b b d b b b d d d d d d d d f f f f f 8 8 8 8 8 8 f f 8 8 f f 8 8 f 8 8 8 8 f .
                . . . . . . d d d d d d d d d d d d d d d d f f f f f f 8 8 8 8 8 8 8 f f 8 8 8 f 8 8 f f 8 8 8 8 f
                . . . . . . . d d d d b b b d d d d d d d f f f f f f 8 8 8 8 8 8 8 8 f f 8 8 8 8 8 8 f f f 8 8 8 f
                . . . . . . . 8 d d d d d d d d d d d f f f f f 8 8 8 8 8 8 d 8 d d 8 f 8 8 8 8 8 8 8 f f f 8 8 8 f
                . . d d d d d 8 8 8 d d d d d d d f f f f 8 8 8 8 8 8 8 8 8 d d d d d d 8 8 8 8 8 8 8 8 f f 8 f 8 f
                . d d d d d d 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f f 8 8 2 2 2 2 d d d d d 8 8 8 8 8 8 8 f 8 f f f
                . d d d d d d 8 8 8 8 8 8 8 8 8 8 2 2 2 2 2 2 f f f f f 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 8 f f f
                . d f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f f f 2 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 f f f
                2 f f f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f f f 2 2 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 f f
                2 f f f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f 2 2 2 2 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 f
                2 f f f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f f 2 2 2 2 2 2 d d d 8 8 8 8 8 8 8 f
                2 2 f f f 2 2 2 2 2 2 2 2 2 2 2 2 f f f f f f f f f f f f f f f f f f 2 2 2 2 2 d d 8 8 8 8 8 8 8 f
                2 2 2 f f f f f f f f f f f f f f f f f f f f f f f f f f f 8 8 8 f f f 2 2 2 2 2 d 8 8 8 8 8 8 8 f
                2 c c c c f f f f f f f f f f f f f f f f f f f f f f f d 8 8 8 8 8 8 f f 2 2 2 2 2 8 8 8 8 8 8 8 f
                . 2 c c f f f f f f f f f f f f f f f f f f f f f f f d d 8 8 8 d 8 8 f f f 2 2 2 2 2 8 8 8 8 8 8 f
                . d d d 8 8 8 f f f f f f f f f f f f f f f f f f f f d d 8 8 8 d d 8 f f f f 2 2 2 2 2 8 8 8 8 8 f
                . d d 8 8 8 8 c c f f f f f f f f f f f f f f f f f f d d 8 8 8 8 d 8 f f d d f 2 2 2 2 2 8 8 8 8 f
                d d d 8 8 8 8 8 c c c c f f f f f f f f f f f f f f f d d 8 8 8 8 8 d f d d 8 8 8 2 2 2 2 2 8 8 8 f
                d d d 8 8 8 8 8 . d d d 8 8 8 f f f f f f f f f f f f d d 8 8 8 8 8 d f d d 8 8 8 8 2 2 2 2 2 8 8 f
                d d d 8 8 8 8 8 . d d 8 8 8 8 c c f f f f f f f f f f f d d 8 8 8 8 8 d d d 8 8 8 8 8 2 2 2 2 2 8 f
                d d d 8 8 8 8 8 . d d 8 8 8 8 c c c f f f f f f f f f f d d 8 8 8 8 f d d 8 8 8 8 8 8 d 2 2 2 2 2 f
                . d d 8 8 8 8 8 . d d 8 8 8 8 . d d 8 8 8 8 8 f f f f f f d d 8 8 f f d d 8 8 8 8 8 8 d d 2 2 2 2 f
                . d d d 8 8 8 . . d d 8 8 8 8 . d d 8 8 8 8 8 f f f f f f f f f f f f d d d 8 8 8 8 8 d 8 8 2 2 2 f
                . . . . . . . . . d d 8 8 8 8 . d d 8 8 8 8 8 . . . . . . . . . . . . d d d d 8 8 8 8 d 8 8 8 2 2 .
                . . . . . . . . . d d d 8 8 8 . d d 8 8 8 8 8 . . . . . . . . . . . . d d 8 d 8 8 8 8 d 8 8 8 8 8 .
                . . . . . . . . . . d d 8 8 . . . d d 8 8 8 . . . . . . . . . . . . . d d 8 8 8 8 8 d d 8 8 8 8 8 .
                . . . . . . . . . . . . . . . . . d d 8 8 . . . . . . . . . . . . . . . d d 8 8 8 . d d 8 8 8 8 8 .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . d d d 8 8 8 8 .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . d d d 8 8 . .
                """),
            SpriteKind2.UI)
        date = sprites.create(img("""
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . 1 1 1 . . . . . . . . . . . . . . . . . . . 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . 1 . b b 1 . . . . . . . . . . . . . . . . . . 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . 1 . b . . . b . 1 . 1 . 1 . . 1 . . . 1 1 1 . . 1 1 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . 1 b . . . . . . 1 1 . b 1 b . 1 b . 1 . b b b . 1 b b 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . 1 b . . . . . . 1 b b . 1 b . 1 b . . 1 1 . . . 1 b . 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . 1 . . . 1 . . 1 b . . 1 b . 1 b . . . b 1 . . 1 b . 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . 1 1 1 . b . 1 b . . . 1 1 1 b . 1 1 1 . b . 1 b . 1 b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . b b b . . . b . . . . b b b . . b b b . . . b . . b . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 . . . . . . .
                . . . . . 1 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 1 . . . . .
                . . . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . . . .
                . . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . . .
                . . 1 3 3 3 3 3 3 3 3 1 1 1 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . .
                . 1 3 3 3 3 3 3 3 3 3 1 b b b 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 .
                . 1 3 3 3 3 3 3 3 3 3 1 b 3 3 3 1 3 3 3 1 1 3 3 3 3 3 3 1 3 3 1 3 3 3 1 1 3 3 3 1 3 3 1 3 3 3 3 3 1 3 3 3 1 3 3 3 1 1 3 3 3 1 1 1 3 3 3 1 1 1 3 3 3 3 1 1 3 3 3 3 3 3 3 1 1 1 3 3 3 1 1 3 3 3 3 3 3 3 1 1 3 3 3 1 1 1 3 3 3 3 3 3 3 1 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 .
                1 3 3 3 3 3 3 3 3 3 3 1 b 3 3 3 1 b 3 1 3 b 1 3 3 3 3 3 1 b 3 1 b 3 1 3 b 1 3 3 1 b 3 1 b 3 3 3 3 1 b 1 3 1 b 3 3 3 b 1 3 3 1 b b 1 3 3 1 b b 1 3 3 3 3 b 1 3 3 3 3 3 1 3 b 1 b 3 1 3 b 1 3 3 3 3 3 1 3 b 1 3 3 1 b b 1 3 3 3 3 3 3 3 b 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 3 1 b 3 3 3 1 b 3 1 b 3 1 b 3 3 3 3 1 b 3 1 b 3 1 b 3 1 b 3 1 b 3 1 b 3 3 3 3 1 b 1 b 1 b 3 3 1 1 1 b 3 1 b 3 1 b 3 1 b 3 1 b 3 3 1 1 1 b 3 3 3 3 1 b 3 1 b 3 1 b 3 1 b 3 3 3 3 1 b 3 1 b 3 1 b 3 1 b 3 3 3 3 3 1 1 1 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 3 1 b 3 3 1 3 b 3 1 b 3 1 b 3 3 3 3 3 1 1 3 b 3 1 b 3 1 b 3 1 b 3 1 b 3 3 3 3 3 1 3 1 3 b 3 1 3 b 1 b 3 1 b 3 1 b 3 1 b 3 1 b 3 1 3 b 1 b 3 3 3 3 1 b 3 1 b 3 1 b 3 1 b 3 3 3 3 1 b 3 1 b 3 1 b 3 1 b 3 3 3 3 1 3 b 1 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 3 1 1 1 1 3 b 3 3 3 1 1 3 b 3 3 3 3 3 3 1 b 3 3 3 1 1 3 b 3 3 1 1 1 b 3 3 3 3 3 1 b 1 b 3 3 3 1 1 1 b 3 1 b 3 1 b 3 1 b 3 1 b 3 3 1 1 1 b 3 3 3 3 3 1 1 1 b 3 3 1 1 3 b 3 3 3 3 3 1 1 3 b 3 1 b 3 1 b 3 3 3 3 3 1 1 1 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 3 3 b b b b 3 3 3 3 3 b b 3 3 3 3 3 3 1 3 b 3 3 3 3 b b 3 3 3 3 b b b 3 3 3 3 3 3 b 3 b 3 3 3 3 b b b 3 3 b 3 3 b 3 3 b 3 3 b 3 3 3 b b b 3 3 3 3 3 3 b 1 b 3 3 3 b b 3 3 3 3 3 3 3 b b 3 3 3 b 3 3 b 3 3 3 3 3 3 b b b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 1 3 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                d 3 3 3 3 3 3 3 3 3 3 3 3 3 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 d
                b 3 3 3 3 3 3 3 3 3 3 3 3 3 1 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 1 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 3 3 3 3 1 b 3 3 3 3 3 3 3 1 3 3 3 3 3 3 3 3 3 3 b b 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 3 3 1 1 1 b 3 3 1 1 3 3 1 1 1 1 3 3 1 1 3 3 3 3 3 3 1 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 3 1 3 b 1 b 3 3 3 b 1 3 3 1 b b b 1 3 b 1 3 3 3 3 1 3 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 3 1 b 3 1 b 3 3 1 1 1 b 3 1 b 3 3 1 1 1 1 b 3 3 1 3 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 3 1 b 3 1 b 3 1 3 b 1 b 3 1 b 3 3 1 b b b b 3 3 3 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b
                . b 3 3 3 3 3 3 3 3 3 3 1 1 1 b 3 3 1 1 1 b 3 3 1 1 3 3 1 1 1 3 3 3 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b .
                . b 3 3 3 3 3 3 3 3 3 3 3 b b b 3 3 3 b b b 3 3 3 b b 3 3 b b b 3 3 3 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b .
                . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . .
                . . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . . .
                . . . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . . . .
                . . . . . b b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b b . . . . .
                . . . . . . . b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b b . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                """),
            SpriteKind2.UI)
        yes = sprites.create(img("""
                . . . . . . . 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 . . . . . . .
                . . . . . 1 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 1 . . . . .
                . . . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . . . .
                . . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . . .
                . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . .
                . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 .
                . 1 3 3 3 3 3 1 3 3 3 3 3 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 .
                1 3 3 3 3 3 3 b 1 3 3 3 1 b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 1 3 3 3 1 3 3 3 1 1 1 1 3 3 3 3 1 1 1 1 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 b 1 3 1 b 3 3 1 b b b b 1 3 3 1 b b b b 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 b 1 b 3 3 3 1 3 3 3 3 1 3 3 1 3 3 3 3 3 3 3 3 3 3 1
                b 3 3 3 3 3 3 3 3 3 1 3 3 3 3 1 1 1 1 1 1 3 3 b 1 1 1 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 1 3 3 3 3 1 b b b b b 3 3 3 b b b 1 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 1 3 3 3 3 1 3 3 3 3 1 3 3 3 3 3 3 1 3 3 3 3 3 3 b
                . b 3 3 3 3 3 3 3 3 1 3 3 3 3 b 1 1 1 1 b 3 3 1 1 1 1 b 3 3 3 3 3 b .
                . b 3 3 3 3 3 3 3 3 b 3 3 3 3 3 b b b b 3 3 3 b b b b 3 3 3 3 3 3 b .
                . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . .
                . . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . . .
                . . . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . . . .
                . . . . . b b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b b . . . . .
                . . . . . . . b b b b b b b b b b b b b b b b b b b b b . . . . . . .
                """),
            SpriteKind2.Button)
        no = sprites.create(img("""
                . . . . . . . 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 . . . . . . .
                . . . . . 1 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 1 . . . . .
                . . . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . . . .
                . . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . . .
                . . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 . .
                . 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 .
                . 1 3 3 3 3 3 3 3 3 1 1 3 3 3 3 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1 .
                1 3 3 3 3 3 3 3 3 3 1 1 3 3 3 3 1 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 1 b 1 3 3 3 1 3 3 3 1 1 1 1 3 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 1 3 1 3 3 3 1 3 3 1 b b b b 1 3 3 3 3 3 3 3 3 3 1
                1 3 3 3 3 3 3 3 3 3 1 3 b 1 3 3 1 3 3 1 3 3 3 3 1 3 3 3 3 3 3 3 3 3 1
                b 3 3 3 3 3 3 3 3 3 1 3 3 b 1 3 1 3 3 1 3 3 3 3 1 3 3 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 1 3 3 3 1 3 1 3 3 1 3 3 3 3 1 3 3 3 3 3 3 3 3 3 b
                b 3 3 3 3 3 3 3 3 3 1 3 3 3 b 1 1 3 3 1 3 3 3 3 1 3 3 3 3 3 3 3 3 3 b
                . b 3 3 3 3 3 3 3 3 1 3 3 3 3 1 1 3 3 b 1 1 1 1 b 3 3 3 3 3 3 3 3 b .
                . b 3 3 3 3 3 3 3 3 b 3 3 3 3 b b 3 3 3 b b b b 3 3 3 3 3 3 3 3 3 b .
                . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . .
                . . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . . .
                . . . . b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b . . . .
                . . . . . b b 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 b b . . . . .
                . . . . . . . b b b b b b b b b b b b b b b b b b b b b . . . . . . .
                """),
            SpriteKind2.Button)
        clicker = sprites.create(img("""
                . . . . . . . .
                . . . . . . . .
                . . 7 7 7 7 . .
                . . 7 7 7 7 . .
                . . 7 7 7 7 . .
                . . 7 7 7 7 . .
                . . . . . . . .
                . . . . . . . .
                """),
            SpriteKind.player)
        cursor = sprites.create(img("""
                . . . . . f f c . . . . . . . . . .
                . . . . f 1 1 f c . . . . . . . . .
                . . . . f 1 1 f c . . . . . . . . .
                . . . . f 1 1 f c . . . . . . . . .
                . . . . f 1 1 f c c . . . . . . . .
                . . . . f 1 1 f f f c c . . . . . .
                . . . . f 1 1 f 1 1 f f f c c . . .
                . . . . f 1 1 f 1 1 f 1 1 f f c . .
                . . . . f 1 1 f 1 1 f 1 1 f 1 f c .
                f f f . f 1 1 1 1 1 f 1 1 f 1 1 f c
                f 1 1 f f 1 1 1 1 1 1 1 1 f 1 1 f c
                f 1 1 1 f 1 1 1 1 1 1 1 1 1 1 1 f c
                . f 1 1 1 1 1 1 1 1 1 1 1 1 1 1 f c
                . . f 1 1 1 1 1 1 1 1 1 1 1 1 1 f c
                . . f 1 1 1 1 1 1 1 1 1 1 1 1 1 f c
                . . . f 1 1 1 1 1 1 1 1 1 1 1 1 f c
                . . . f 1 1 1 1 1 1 1 1 1 1 1 f c .
                . . . . f 1 1 1 1 1 1 1 1 1 1 f c .
                . . . . f 1 1 1 1 1 1 1 1 1 f c . .
                . . . . . f 1 1 1 1 1 1 1 1 f c . .
                . . . . . f 1 1 1 1 1 1 1 1 f c . .
                . . . . . f f f f f f f f f f c . .
                . . . . . . c c c c c c c c c . . .
                """),
            SpriteKind.player)
        senpai.set_position(120, 40)
        date.set_position(80, 98)
        cursor.set_position(80, 60)
        clicker.set_position(70, 47)
        no.set_position(33, 28)
        yes.set_position(24, 55)
        controller.move_sprite(cursor, 100, 100)
        randomizeVel()
        
        def on_on_update4():
            global senpaiNoo
            clicker.set_position(cursor.x - 10, cursor.y - 13)
            checkCollision()
            bumpEdge(yes)
            bumpEdge(no)
            if clicker.overlaps_with(yes):
                if controller.A.is_pressed():
                    stopVel()
                    scene.set_background_color(11)
                    gamejam.win()
                    music.magic_wand.play()
            if clicker.overlaps_with(no):
                if controller.A.is_pressed():
                    stopVel()
                    music.jump_down.play()
                    senpai.set_position(-300, -300)
                    senpaiNoo = sprites.create(img("""
                            . . . . . . . . . . . . . . . . . . . . . d d . . . . . . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . d d d d . . . . d d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . d d d d . . . . d d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . d . d . . d d d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . d . d d d d d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . d . d d d d . d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . d d d d d d d . d d . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . d . d d d d d . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . . . . d d d d d . d d . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . d d d d d . d d d . d d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . d d d d d d . d . d . d d d d d . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . d . d . d d d . d . d d d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . d d d . d d d d . d . d d d d . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . d d d d d d d d d d d . d d . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . d d d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . d d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . . d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . d d d d d d d d d d d . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . d f f f f f f f d d . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . f f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . f f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . . . f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . . . f f f f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . . . d d d d d d d d d d f f f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . . d d d d d d d d d d d d d d f f f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . . d d d d d d d d d d d d d d d d d f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . . d d d d d d d d d d d d d d d d d d f f f f . . . . . . . . . . . . . . . . . . . . . .
                            . . . . . d d b b d d d d d d d b c d d d d d d d f f f f . . . . . . . . . . . . . . . . . . . . .
                            . . . . d d d c b d d d d d d d d d c c c c b d d d f f f . . . . . . . . . . . . . . . . . . . . .
                            . . . . d d c d d d d d d d d d d d d d d d c c c b f f f . . . . . . . . . . . . . . . . . . . . .
                            . . . d b c d d d d d d d d d d d d d d d d d d d d d f f f . . . . . . . . . . . . . . . . . . . .
                            . . . d d d d d d d d d d d d d d d d c c c c c d d d f f f . . . . . . . . . . . . . . . . . . . .
                            . . . d d c c c c d d d d d d d b b c b b b b b b d d f f f f f f f f f f f . . . . . . . . . . . .
                            . . d d c b b b b c d d d d d d d c b f f f b b c b d f f f f 8 8 8 8 8 f 8 f . . . . . . . . . . .
                            . . d c b f f f b b c d d d d d d c b f f c d d 1 c d f f f f 8 8 8 8 8 f 8 8 f . . . . . . . . . .
                            . . d c d f f c d 1 d d d d d d d d d f c c d 1 1 d d f f f f 8 5 5 5 5 f 8 8 8 f . . . . . . . . .
                            . . d d 1 f c c d 3 d d d d d d d d d d 3 3 d 3 3 d d f f f f 8 5 f f 5 f 8 8 8 8 f . . . . . . . .
                            . . d d d d 3 3 3 3 d d d d d d d d 3 d d 3 3 d 3 d d f f f f 8 5 f f 5 f 8 8 8 8 8 f . . . . . . .
                            . . d 3 3 3 d 3 d d d d d d d d d d 3 3 3 d 3 3 d 3 d f f f f 8 5 5 5 5 f 8 8 8 8 8 8 f . . . . . .
                            . . d 3 3 3 3 3 d d d d d d d d d d d 3 3 d d 3 d d d f f f 8 8 8 8 8 8 f 8 f 8 8 8 8 8 f . . . . .
                            . . . d 3 d d d d d d d d d d d d d d d d d d d d d f f f f 8 8 8 8 8 8 f 8 f f 8 8 8 8 8 f . . . .
                            . . . d d d d d d d d f f f d d d d d d d d d d d f f f f f f f f f 8 8 f 8 f f f 8 8 8 8 8 f . . .
                            . . . . d d d d d d d f f f f d d d d d d d d d d f f f f 8 8 8 8 f f f f 8 f f f 8 8 8 8 8 8 f . .
                            . . . . . d d d d d d f c c c d d d d d d d d d f f f f f 8 8 8 8 8 8 f f 8 8 f f 8 8 f 8 8 8 8 f .
                            . . . . . . d d d d d d d d d d d d d d d d f f f f f f 8 8 8 8 8 8 8 f f 8 8 8 f 8 8 f f 8 8 8 8 f
                            . . . . . . . d d d d d d d d d d d d d d f f f f f f 8 8 8 8 8 8 8 8 f f 8 8 8 8 8 8 f f f 8 8 8 f
                            . . . . . . . 8 d d d d d d d d d d d f f f f f 8 8 8 8 8 8 d 8 d d 8 f 8 8 8 8 8 8 8 f f f 8 8 8 f
                            . . d d d d d 8 8 8 d d d d d d d f f f f 8 8 8 8 8 8 8 8 8 d d d d d d 8 8 8 8 8 8 8 8 f f 8 f 8 f
                            . d d d d d d 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 f f f 8 8 2 2 2 2 d d d d d 8 8 8 8 8 8 8 f 8 f f f
                            . d d d d d d 8 8 8 8 8 8 8 8 8 8 2 2 2 2 2 2 f f f f f 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 8 f f f
                            . d f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f f f 2 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 f f f
                            2 f f f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f f f 2 2 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 f f
                            2 f f f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f 2 2 2 2 2 2 2 2 2 2 2 d d d d 8 8 8 8 8 8 8 f
                            2 f f f f f 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 f f f f 2 2 2 2 2 2 d d d 8 8 8 8 8 8 8 f
                            2 2 f f f 2 2 2 2 2 2 2 2 2 2 2 2 f f f f f f f f f f f f f f f f f f 2 2 2 2 2 d d 8 8 8 8 8 8 8 f
                            2 2 2 f f f f f f f f f f f f f f f f f f f f f f f f f f f 8 8 8 f f f 2 2 2 2 2 d 8 8 8 8 8 8 8 f
                            2 c c c c f f f f f f f f f f f f f f f f f f f f f f f d 8 8 8 8 8 8 f f 2 2 2 2 2 8 8 8 8 8 8 8 f
                            . 2 c c f f f f f f f f f f f f f f f f f f f f f f f d d 8 8 8 d 8 8 f f f 2 2 2 2 2 8 8 8 8 8 8 f
                            . d d d 8 8 8 f f f f f f f f f f f f f f f f f f f f d d 8 8 8 d d 8 f f f f 2 2 2 2 2 8 8 8 8 8 f
                            . d d 8 8 8 8 c c f f f f f f f f f f f f f f f f f f d d 8 8 8 8 d 8 f f d d f 2 2 2 2 2 8 8 8 8 f
                            d d d 8 8 8 8 8 c c c c f f f f f f f f f f f f f f f d d 8 8 8 8 8 d f d d 8 8 8 2 2 2 2 2 8 8 8 f
                            d d d 8 8 8 8 8 . d d d 8 8 8 f f f f f f f f f f f f d d 8 8 8 8 8 d f d d 8 8 8 8 2 2 2 2 2 8 8 f
                            d d d 8 8 8 8 8 . d d 8 8 8 8 c c f f f f f f f f f f f d d 8 8 8 8 8 d d d 8 8 8 8 8 2 2 2 2 2 8 f
                            d d d 8 8 8 8 8 . d d 8 8 8 8 c c c f f f f f f f f f f d d 8 8 8 8 f d d 8 8 8 8 8 8 d 2 2 2 2 2 f
                            . d d 8 8 8 8 8 . d d 8 8 8 8 . d d 8 8 8 8 8 f f f f f f d d 8 8 f f d d 8 8 8 8 8 8 d d 2 2 2 2 f
                            . d d d 8 8 8 . . d d 8 8 8 8 . d d 8 8 8 8 8 f f f f f f f f f f f f d d d 8 8 8 8 8 d 8 8 2 2 2 f
                            . . . . . . . . . d d 8 8 8 8 . d d 8 8 8 8 8 . . . . . . . . . . . . d d d d 8 8 8 8 d 8 8 8 2 2 .
                            . . . . . . . . . d d d 8 8 8 . d d 8 8 8 8 8 . . . . . . . . . . . . d d 8 d 8 8 8 8 d 8 8 8 8 8 .
                            . . . . . . . . . . d d 8 8 . . . d d 8 8 8 . . . . . . . . . . . . . d d 8 8 8 8 8 d d 8 8 8 8 8 .
                            . . . . . . . . . . . . . . . . . d d 8 8 . . . . . . . . . . . . . . . d d 8 8 8 . d d 8 8 8 8 8 .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . d d d 8 8 8 8 .
                            . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . d d d 8 8 . .
                            """),
                        SpriteKind2.UI)
                    senpaiNoo.set_position(120, 40)
                    scene.set_background_color(14)
            def stopVel():
                global velocity
                velocity = 0
                yes.vx = velocity
                yes.vy = velocity
                no.vx = velocity
                no.vy = velocity
                controller.move_sprite(cursor, 0, 0)
            def bumpEdge(mySprite: Sprite):
                if mySprite.left < 0:
                    mySprite.vx = velMult
                if mySprite.right > scene.screen_width():
                    mySprite.vx = velMult * -1
                if mySprite.top < 0:
                    mySprite.vy = velMult
                if mySprite.bottom > scene.screen_height():
                    mySprite.vy = velMult * -1
            def checkCollision():
                if cursor.x < 16:
                    cursor.set_position(cursor.x + 2, cursor.y)
                if cursor.x > 156:
                    cursor.set_position(cursor.x - 2, cursor.y)
                if cursor.y < 16:
                    cursor.set_position(cursor.x, cursor.y + 2)
                if cursor.y > 112:
                    cursor.set_position(cursor.x, cursor.y - 2)
        game.on_update(on_on_update4)
        
        def randomizeVel():
            _date.eitherOr()
            yes.vx = velocity
            _date.eitherOr()
            yes.vy = velocity
            _date.eitherOr()
            no.vx = velocity
            _date.eitherOr()
            no.vy = velocity
    def eitherOr():
        global velocity
        if randint(0, 1) == 0:
            velocity = velMult * -1
        else:
            velocity = velMult
@namespace
class SpriteKind2:
    Destroy = SpriteKind.create()
    Avoid = SpriteKind.create()
    Collect = SpriteKind.create()
@namespace
class _dac:
    def main11():
        projectile4: Sprite = None
        squareship: Sprite = None
        
        def on_a_pressed2():
            nonlocal projectile4
            projectile4 = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . d d d d d d . . . . .
                    . . . . . d d d d d d . . . . .
                    . . . . . d d . . d d . . . . .
                    . . . . . d d . . d d . . . . .
                    . . . . . d d d d d d . . . . .
                    . . . . . d d d d d d . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                squareship,
                1000,
                0)
        controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed2)
        
        gamejam.win(False)
        
        def on_on_overlap11(sprite11, otherSprite11):
            gamejam.win(False)
            sprite11.destroy()
            otherSprite11.destroy()
            scene.camera_shake(4, 500)
        sprites.on_overlap(SpriteKind.player, SpriteKind2.Destroy, on_on_overlap11)
        
        destroyed = False
        collected = False
        
        def on_on_overlap12(sprite12, otherSprite12):
            sprite12.destroy()
            otherSprite12.destroy()
        sprites.on_overlap(SpriteKind.projectile, SpriteKind2.Destroy, on_on_overlap12)
        
        
        def on_on_overlap13(sprite13, otherSprite13):
            gamejam.win(False)
            sprite13.destroy()
            otherSprite13.destroy()
            scene.camera_shake(4, 500)
        sprites.on_overlap(SpriteKind.player, SpriteKind2.Avoid, on_on_overlap13)
        
        
        def on_on_overlap14(sprite14, otherSprite14):
            gamejam.win(False)
            sprite14.destroy()
            otherSprite14.destroy()
        sprites.on_overlap(SpriteKind.projectile, SpriteKind2.Avoid, on_on_overlap14)
        
        
        def on_on_overlap15(sprite15, otherSprite15):
            otherSprite15.destroy()
        sprites.on_overlap(SpriteKind.player, SpriteKind2.Collect, on_on_overlap15)
        
        
        def on_on_overlap16(sprite16, otherSprite16):
            gamejam.win(False)
            sprite16.destroy()
            otherSprite16.destroy()
        sprites.on_overlap(SpriteKind.projectile, SpriteKind2.Collect, on_on_overlap16)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        scene.set_background_color(2)
        # Splash instruction text for the player.
        gamejam.show_instruction("DESTROY", 800)
        scene.set_background_color(5)
        # Splash instruction text for the player.
        gamejam.show_instruction("AVOID", 800)
        scene.set_background_color(7)
        # Splash instruction text for the player.
        gamejam.show_instruction("COLLECT", 800)
        scene.set_background_color(15)
        effects.blizzard.start_screen_effect(5000)
        squareship = sprites.create(img("""
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 . . . . . . . . . . . . 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                """),
            SpriteKind.player)
        squareship.set_position(12, 60)
        controller.move_sprite(squareship)
        destroyMe = sprites.create(img("""
                2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 . . . . . . . . . . . . 2 2
                2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2
                """),
            SpriteKind2.Destroy)
        avoidMe = sprites.create(img("""
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                """),
            SpriteKind2.Avoid)
        collectMe = sprites.create(img("""
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 . . . . . . . . . . . . 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                """),
            SpriteKind2.Collect)
        squaredron = [destroyMe, avoidMe, collectMe]
        random = squaredron.remove_at(randint(0, 2))
        random.set_position(200, randint(16, 104))
        random.set_velocity(-160, 0)
        random = squaredron.remove_at(randint(0, 1))
        random.set_position(280, randint(16, 104))
        random.set_velocity(-160, 0)
        random = squaredron.remove_at(0)
        random.set_position(360, randint(16, 104))
        random.set_velocity(-160, 0)
        
        def on_on_destroyed(sprite17):
            nonlocal destroyed
            if destroyMe.x > 10:
                destroyed = True
                if collected:
                    gamejam.win(True)
        sprites.on_destroyed(SpriteKind2.Destroy, on_on_destroyed)
        
        
        def on_on_destroyed2(sprite18):
            nonlocal collected
            if collectMe.x > 10:
                collected = True
                if destroyed:
                    gamejam.win(True)
        sprites.on_destroyed(SpriteKind2.Collect, on_on_destroyed2)
        
@namespace
class SpriteKind2:
    Effect = SpriteKind.create()
@namespace
class _dodge:
    RandomNum = 0
    MissleSpeed = 0
    Missle: Sprite = None
    Explosion: Sprite = None
    GameActive = False
    MissleList: List[Sprite] = []
    PlaneSpeed = 0
    Plane: Sprite = None
    MisslePictureN: Image = None
    PlanePictureS: Image = None
    PlanePictureW: Image = None
    PlanePictureE: Image = None
    PlanePictureN: Image = None
    def SpawnMissle(x2: number, y2: number):
        global Missle, MissleSpeed
        Missle = sprites.create(MisslePictureN, SpriteKind.enemy)
        music.pew_pew.play()
        MissleSpeed = 100
        Missle.follow(Plane, MissleSpeed)
        Missle.set_position(x2, y2)
        MissleList.append(Missle)
    def main12():
        global PlanePictureN, PlanePictureE, PlanePictureW, PlanePictureS, MisslePictureN, Plane, PlaneSpeed, MissleList, GameActive
        
        def on_left_pressed2():
            Plane.vx = 0 - PlaneSpeed
            Plane.set_image(PlanePictureW)
        controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed2)
        
        
        def on_up_pressed2():
            Plane.vy = 0 - PlaneSpeed
            Plane.set_image(PlanePictureN)
        controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed2)
        
        
        def on_right_pressed2():
            Plane.vx = PlaneSpeed
            Plane.set_image(PlanePictureE)
        controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed2)
        
        
        def on_on_overlap17(sprite19, otherSprite17):
            global Explosion, GameActive
            scene.set_background_color(2)
            Explosion = sprites.create(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . 5 5 5 5 5 . . . . . .
                    . . . . 5 4 4 4 4 4 5 . . . . .
                    . . . 5 4 4 4 4 4 4 4 5 . . . .
                    . . 5 4 4 4 4 2 4 4 4 4 5 . . .
                    . 5 4 4 4 4 2 2 2 4 4 4 4 5 . .
                    . 5 4 4 4 2 2 2 2 2 4 4 4 5 . .
                    . 5 4 4 2 2 2 2 2 2 2 4 4 5 . .
                    . 5 4 4 4 2 2 2 2 2 4 4 4 5 . .
                    . 5 4 4 4 4 2 2 2 4 4 4 4 5 . .
                    . . 5 4 4 4 4 2 4 4 4 4 5 . . .
                    . . . 5 4 4 4 4 4 4 4 5 . . . .
                    . . . . 5 4 4 4 4 4 5 . . . . .
                    . . . . . 5 5 5 5 5 . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                SpriteKind2.Effect)
            Explosion.set_position(Plane.x, Plane.y)
            Plane.destroy()
            scene.camera_shake(10, 500)
            gamejam.win(False)
            music.play_tone(100, music.beat(BeatFraction.QUARTER))
            music.play_tone(90, music.beat(BeatFraction.HALF))
            GameActive = False
            music.play_melody("C5 F C - - - - - ", 150)
        sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap17)
        
        
        def on_down_pressed2():
            Plane.vy = PlaneSpeed
            Plane.set_image(PlanePictureS)
        controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed2)
        
        scene.set_background_color(9)
        gamejam.set_debug(True)
        gamejam.show_instruction("DODGE", 500)
        PlanePictureN = img("""
            . . . . 9 . . . .
            . . . . d . . . .
            . . . d d d . . .
            . . d d d d d . .
            . d d d d d d d .
            d d d d d d d d d
            . d . . d . . d .
            . . . . d . . . .
            . . 7 7 d 7 7 . .
            . . . . d . . . .
            """)
        PlanePictureE = img("""
            . . . . . d . . . .
            . . . . d d d . . .
            . . . d d d . . 7 .
            . . d d d d . . 7 .
            9 d d d d d d d d d
            . . d d d d . . 7 .
            . . . d d d . . 7 .
            . . . . d d d . . .
            . . . . . d . . . .
            """)
        PlanePictureW = img("""
            . . . . . d . . . .
            . . . . d d d . . .
            . . . d d d . . 7 .
            . . d d d d . . 7 .
            9 d d d d d d d d d
            . . d d d d . . 7 .
            . . . d d d . . 7 .
            . . . . d d d . . .
            . . . . . d . . . .
            """)
        PlanePictureS = img("""
            . . . . 9 . . . .
            . . . . d . . . .
            . . . d d d . . .
            . . d d d d d . .
            . d d d d d d d .
            d d d d d d d d d
            . d . . d . . d .
            . . . . d . . . .
            . . 7 7 d 7 7 . .
            . . . . d . . . .
            """)
        MisslePictureW = img("""
            . . . . . 2 . . .
            . . . . . 2 2 . .
            f 5 2 2 2 2 2 4 5
            . . . . . 2 2 . .
            . . . . . 2 . . .
            """)
        MisslePictureS = img("""
            . . f . .
            . . 5 . .
            . . 2 . .
            . . 2 . .
            . . 2 . .
            2 2 2 2 2
            . 2 2 2 .
            . . 4 . .
            . . 5 . .
            """)
        MisslePictureE = img("""
            . . . . . 2 . . .
            . . . . . 2 2 . .
            f 5 2 2 2 2 2 4 5
            . . . . . 2 2 . .
            . . . . . 2 . . .
            """)
        MisslePictureN = img("""
            . . f . .
            . . 5 . .
            . . 2 . .
            . . 2 . .
            . . 2 . .
            2 2 2 2 2
            . 2 2 2 .
            . . 4 . .
            . . 5 . .
            """)
        PlanePictureE.flip_x()
        PlanePictureS.flip_y()
        MisslePictureW.flip_x()
        MisslePictureS.flip_y()
        Plane = sprites.create(PlanePictureE, SpriteKind.player)
        PlaneSpeed = 100
        MissleList = sprites.all_of_kind(SpriteKind.enemy)
        GameActive = True
        Plane.set_stay_in_screen(True)
        gamejam.win(True)
        
        def on_update_interval4():
            global RandomNum
            if GameActive:
                RandomNum = randint(0, 3)
                if RandomNum == 0:
                    SpawnMissle(0, 0)
                if RandomNum == 1:
                    SpawnMissle(160, 0)
                if RandomNum == 2:
                    SpawnMissle(0, 160)
                if RandomNum == 3:
                    SpawnMissle(160, 160)
        game.on_update_interval(1000, on_update_interval4)
        
        
        def on_on_update5():
            for value in MissleList:
                if abs(value.vx) > abs(value.vy):
                    if value.vx > 0:
                        value.set_image(MisslePictureW)
                    else:
                        value.set_image(MisslePictureE)
                else:
                    if value.vy > 0:
                        value.set_image(MisslePictureS)
                    else:
                        value.set_image(MisslePictureN)
        game.on_update(on_on_update5)
        
@namespace
class _catchdog:
    def main13():
        bad_guy: Sprite = None
        doggie: Sprite = None
        hit2: bool = False
        Daiana = sprites.create(img("""
                . . . . . f f 4 4 f f . . . . .
                . . . . f 5 4 5 5 4 5 f . . . .
                . . . f e 4 5 5 5 5 4 e f . . .
                . . f b 3 e 4 4 4 4 e 3 b f . .
                . . f 3 3 3 3 3 3 3 3 3 3 f . .
                . f 3 3 e b 3 e e 3 b e 3 3 f .
                . f 3 3 f f e e e e f f 3 3 f .
                . f b b f b f e e f b f b b f .
                . f b b e 1 f 4 4 f 1 e b b f .
                f f b b f 4 4 4 4 4 4 f b b f f
                f b b f f f e e e e f f f b b f
                . f e e f b d d d d b f e e f .
                . . e 4 c d d d d d d c 4 e . .
                . . e f b d b d b d b b f e . .
                . . . f f 1 d 1 d 1 d f f . . .
                . . . . . f f b b f f . . . . .
                """),
            SpriteKind.player)
        
        def on_on_overlap18(sprite20, otherSprite18):
            nonlocal hit2
            doggie.set_position(randint(10, 160), randint(10, 120))
            info.change_score_by(1)
            if info.score() >= 4 and not hit2:
                gamejam.win(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap18)
        
        
        def on_on_overlap19(sprite21, otherSprite19):
            nonlocal hit2
            hit2 = True
            scene.camera_shake(2)
            otherSprite19.destroy()
        sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap19)
        
        scene.set_background_color(3)
        effects.smiles.start_screen_effect(5000)
        controller.move_sprite(Daiana)
        doggie = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . 4 4 4 . . . . 4 4 4 . . . .
                . 4 5 5 5 e . . e 5 5 5 4 . . .
                4 5 5 5 5 5 e e 5 5 5 5 5 4 . .
                4 5 5 4 4 5 5 5 5 4 4 5 5 4 . .
                e 5 4 4 5 5 5 5 5 5 4 4 5 e . .
                . e e 5 5 5 5 5 5 5 5 e e . . .
                . . e 5 f 5 5 5 5 f 5 e . . . .
                . . f 5 5 5 4 4 5 5 5 f . f f .
                . . . 4 5 5 f f 5 5 6 f f 5 f .
                . . . f 6 6 6 6 6 6 4 f 5 5 f .
                . . . f 5 5 5 5 5 5 5 4 5 f . .
                . . . . f 5 4 5 f 5 f f f . . .
                . . . . . f f f f f f f . . . .
                """),
            SpriteKind.food)
        
        def on_update_interval5():
            nonlocal bad_guy
            bad_guy = sprites.create(img("""
                    . . . . . . . . . . . . . . f f f . . . . . . .
                    . . . . . . . . . . . . . f 2 f f f f f . . . .
                    . . . . . . . . . . . f f 2 2 e e e e e f f . .
                    . . . . . . . . . . f f 2 2 2 e e e e e e f f .
                    . . . . . . . . . . f e e e e f f f e e e e f .
                    . . . . . . . . . f e 2 2 2 2 e e e f f f f f .
                    . . . . . . . . . f 2 e f f f f f 2 2 2 e f f f
                    . . c c . . . . . f f f e e e f f f f f f f f f
                    . . c d c c . . . f e e 4 4 f b b e 4 4 e f e f
                    . . c c d d c c . . f e d d f b b 4 d 4 e e f .
                    . . . . c d d d c e e f d d d d d 4 e e e f . .
                    . . . . . c c d c d d e e 2 2 2 2 2 2 2 f . . .
                    . . . . . . c c c d d 4 4 e 5 4 4 4 4 4 f . . .
                    . . . . . . . . . e e e e f f f f f f f f . . .
                    . . . . . . . . . . . . . f f . . . f f f . . .
                    """),
                SpriteKind.enemy)
            bad_guy.set_position(randint(10, 160), randint(10, 120))
        game.on_update_interval(1000, on_update_interval5)
        
@namespace
class SpriteKind2:
    MedFood = SpriteKind.create()
    SmolFood = SpriteKind.create()
    BigFood = SpriteKind.create()
@namespace
class _guppy:
    def main14():
        FishSize = 0
        nomnoms = 0
        BigFish: Sprite = None
        MedFish: Sprite = None
        yVel = 0
        xVel = 0
        SmolFish: Sprite = None
        yPos = 0
        xPos3 = 0
        fishsetup = 0
        """
        
        A demo game: eat the donuts to win. Ensure that you're calling the "win game" block somewhere in the code.
        
        """
        
        def on_on_overlap20(sprite22, otherSprite20):
            nonlocal nomnoms
            music.pew_pew.play()
            otherSprite20.destroy()
            nomnoms += 1
        sprites.on_overlap(SpriteKind.player, SpriteKind2.SmolFood, on_on_overlap20)
        
        
        def on_on_overlap21(sprite23, otherSprite21):
            nonlocal nomnoms
            if FishSize >= 1:
                music.pew_pew.play()
                otherSprite21.destroy()
                nomnoms += 1
            else:
                controller.move_sprite(None, 0, 0)
                sprite23.start_effect(effects.disintegrate)
                sprite23.vx = 0
                sprite23.vy = 0
                sprite23.destroy(effects.bubbles, 500)
                music.wawawawaa.play()
        sprites.on_overlap(SpriteKind.player, SpriteKind2.MedFood, on_on_overlap21)
        
        
        def on_on_overlap22(sprite24, otherSprite22):
            nonlocal nomnoms
            if FishSize >= 2:
                music.pew_pew.play()
                otherSprite22.destroy()
                nomnoms += 1
            else:
                sprite24.start_effect(effects.disintegrate)
                controller.move_sprite(sprite24, 0, 0)
                sprite24.vx = 0
                sprite24.vy = 0
                sprite24.destroy(effects.bubbles, 500)
                music.wawawawaa.play()
        sprites.on_overlap(SpriteKind.player, SpriteKind2.BigFood, on_on_overlap22)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        scene.set_background_color(9)
        effects.bubbles.start_screen_effect(2000)
        hongryFish = sprites.create(img("""
                . . . . . . . .
                . . . . . . . .
                4 4 . 4 4 4 4 .
                4 4 4 4 4 4 f 4
                . 4 4 4 4 4 4 4
                4 4 4 4 4 4 f f
                4 4 . 4 4 4 4 .
                . . . . . . . .
                """),
            SpriteKind.player)
        hongryFish.start_effect(effects.bubbles, 500)
        controller.move_sprite(hongryFish, 125, 100)
        hongryFish.set_stay_in_screen(True)
        fish = Math.floor(randint(3, 5))
        LimitMed = Math.floor(fish / 2)
        LimitBig = fish - 1
        while fishsetup < fish:
            xPos3 = randint(10, 150)
            yPos = randint(20, 110)
            while xPos3 >= 60 and xPos3 <= 100:
                xPos3 = randint(10, 150)
            while yPos >= 40 and yPos <= 80:
                yPos = randint(20, 110)
            if fishsetup < fish:
                if fishsetup < LimitBig:
                    if fishsetup < LimitMed:
                        SmolFish = sprites.create(img("""
                                . . . . . . . .
                                . . . . . . . .
                                . . . . . . . .
                                . 8 . 8 8 8 . .
                                . . 8 8 8 8 8 .
                                . 8 . 8 8 8 . .
                                . . . . . . . .
                                . . . . . . . .
                                """),
                            SpriteKind2.SmolFood)
                        xVel = randint(-30, 30)
                        yVel = randint(-10, 10)
                        SmolFish.set_position(xPos3, yPos)
                        SmolFish.set_velocity(xVel, yVel)
                        SmolFish.set_bounce_on_wall(True)
                        if xVel < 0:
                            SmolFish.set_image(img("""
                                . . . . . . . .
                                . . . . . . . .
                                . . . . . . . .
                                . . 8 8 8 . 8 .
                                . 8 8 8 8 8 . .
                                . . 8 8 8 . 8 .
                                . . . . . . . .
                                . . . . . . . .
                                """))
                    else:
                        MedFish = sprites.create(img("""
                                . . . . . . . .
                                . . . . . . . .
                                8 8 . 8 8 8 8 .
                                8 8 8 8 8 8 1 8
                                . 8 8 8 8 8 8 8
                                8 8 8 8 8 8 1 1
                                8 8 . 8 8 8 8 .
                                . . . . . . . .
                                """),
                            SpriteKind2.MedFood)
                        xVel = randint(-15, 15)
                        yVel = randint(-10, 10)
                        MedFish.set_position(xPos3, yPos)
                        MedFish.set_velocity(xVel, yVel)
                        MedFish.set_bounce_on_wall(True)
                        if xVel < 0:
                            MedFish.set_image(img("""
                                . . . . . . . .
                                . . . . . . . .
                                . 8 8 8 8 . 8 8
                                8 1 8 8 8 8 8 8
                                8 8 8 8 8 8 8 .
                                1 1 8 8 8 8 8 8
                                . 8 8 8 8 . 8 8
                                . . . . . . . .
                                """))
                else:
                    BigFish = sprites.create(img("""
                            . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . .
                            . . . . . . 8 8 8 8 . . . . . .
                            8 8 . . . . . 8 8 8 8 . . . . .
                            8 8 8 . . 8 8 8 8 8 8 8 8 . . .
                            8 8 8 8 8 8 8 8 8 8 8 1 8 8 . .
                            . 8 8 8 8 8 8 8 8 8 8 1 8 8 8 .
                            . . 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                            . 8 8 8 8 8 8 8 8 8 8 1 1 1 1 .
                            8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                            8 8 8 . . 8 8 8 8 8 8 8 8 8 . .
                            8 8 . . . . . 8 8 8 8 . . . . .
                            . . . . . . 8 8 8 8 . . . . . .
                            . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . .
                            """),
                        SpriteKind2.BigFood)
                    xVel = randint(-8, 8)
                    yVel = randint(-5, 5)
                    BigFish.set_position(xPos3, yPos)
                    BigFish.set_velocity(xVel, yVel)
                    BigFish.set_bounce_on_wall(True)
                    if xVel < 0:
                        BigFish.set_image(img("""
                            . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . .
                            . . . . . . 8 8 8 8 . . . . . .
                            . . . . . 8 8 8 8 . . . . . 8 8
                            . . . 8 8 8 8 8 8 8 8 . . 8 8 8
                            . . 8 8 1 8 8 8 8 8 8 8 8 8 8 8
                            . 8 8 8 1 8 8 8 8 8 8 8 8 8 8 .
                            . 8 8 8 8 8 8 8 8 8 8 8 8 8 . .
                            . 1 1 1 1 8 8 8 8 8 8 8 8 8 8 .
                            . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8
                            . . 8 8 8 8 8 8 8 8 8 . . 8 8 8
                            . . . . . 8 8 8 8 . . . . . 8 8
                            . . . . . . 8 8 8 8 . . . . . .
                            . . . . . . . . . . . . . . . .
                            . . . . . . . . . . . . . . . .
                            """))
                fishsetup += 1
        # Splash instruction text for the player.
        gamejam.show_instruction("EAT & GROW", 500)
        
        def on_on_update6():
            if SmolFish.vx <= 0:
                SmolFish.set_image(img("""
                    . . . . . . . .
                    . . . . . . . .
                    . . . . . . . .
                    . . 8 8 8 . 8 .
                    . 8 8 8 8 8 . .
                    . . 8 8 8 . 8 .
                    . . . . . . . .
                    . . . . . . . .
                    """))
            else:
                SmolFish.set_image(img("""
                    . . . . . . . .
                    . . . . . . . .
                    . . . . . . . .
                    . 8 . 8 8 8 . .
                    . . 8 8 8 8 8 .
                    . 8 . 8 8 8 . .
                    . . . . . . . .
                    . . . . . . . .
                    """))
            if MedFish.vx <= 0:
                MedFish.set_image(img("""
                    . . . . . . . .
                    . . . . . . . .
                    . 8 8 8 8 . 8 8
                    8 1 8 8 8 8 8 8
                    8 8 8 8 8 8 8 .
                    1 1 8 8 8 8 8 8
                    . 8 8 8 8 . 8 8
                    . . . . . . . .
                    """))
            else:
                MedFish.set_image(img("""
                    . . . . . . . .
                    . . . . . . . .
                    8 8 . 8 8 8 8 .
                    8 8 8 8 8 8 1 8
                    . 8 8 8 8 8 8 8
                    8 8 8 8 8 8 1 1
                    8 8 . 8 8 8 8 .
                    . . . . . . . .
                    """))
            if BigFish.vx <= 0:
                BigFish.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . 8 8 8 8 . . . . . .
                    . . . . . 8 8 8 8 . . . . . 8 8
                    . . . 8 8 8 8 8 8 8 8 . . 8 8 8
                    . . 8 8 1 8 8 8 8 8 8 8 8 8 8 8
                    . 8 8 8 1 8 8 8 8 8 8 8 8 8 8 .
                    . 8 8 8 8 8 8 8 8 8 8 8 8 8 . .
                    . 1 1 1 1 8 8 8 8 8 8 8 8 8 8 .
                    . 8 8 8 8 8 8 8 8 8 8 8 8 8 8 8
                    . . 8 8 8 8 8 8 8 8 8 . . 8 8 8
                    . . . . . 8 8 8 8 . . . . . 8 8
                    . . . . . . 8 8 8 8 . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """))
            else:
                BigFish.set_image(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . 8 8 8 8 . . . . . .
                    8 8 . . . . . 8 8 8 8 . . . . .
                    8 8 8 . . 8 8 8 8 8 8 8 8 . . .
                    8 8 8 8 8 8 8 8 8 8 8 1 8 8 . .
                    . 8 8 8 8 8 8 8 8 8 8 1 8 8 8 .
                    . . 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                    . 8 8 8 8 8 8 8 8 8 8 1 1 1 1 .
                    8 8 8 8 8 8 8 8 8 8 8 8 8 8 8 .
                    8 8 8 . . 8 8 8 8 8 8 8 8 8 . .
                    8 8 . . . . . 8 8 8 8 . . . . .
                    . . . . . . 8 8 8 8 . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """))
        game.on_update(on_on_update6)
        
        
        def on_on_update7():
            nonlocal FishSize
            if nomnoms < LimitMed:
                if hongryFish.vx < 0:
                    hongryFish.set_image(img("""
                        . . . . . . . .
                        . . . . . . . .
                        . 4 4 4 4 . 4 4
                        4 f 4 4 4 4 4 4
                        4 4 4 4 4 4 4 .
                        f f 4 4 4 4 4 4
                        . 4 4 4 4 . 4 4
                        . . . . . . . .
                        """))
                else:
                    hongryFish.set_image(img("""
                        . . . . . . . .
                        . . . . . . . .
                        4 4 . 4 4 4 4 .
                        4 4 4 4 4 4 f 4
                        . 4 4 4 4 4 4 4
                        4 4 4 4 4 4 f f
                        4 4 . 4 4 4 4 .
                        . . . . . . . .
                        """))
            if nomnoms >= LimitMed and nomnoms < LimitBig:
                if FishSize != 1:
                    music.jump_up.play()
                    FishSize = 1
                if hongryFish.vx < 0:
                    hongryFish.set_image(img("""
                        . . . . . 4 4 4 4 . . . . . . .
                        . . . . 4 4 4 4 . . . . . . 4 4
                        . . 4 4 4 4 4 4 4 4 . . . 4 4 4
                        . 4 4 f 4 4 4 4 4 4 4 . 4 4 4 4
                        4 4 4 f 4 4 4 4 4 4 4 4 4 4 4 4
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 .
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 . .
                        f f f f 4 4 4 4 4 4 4 4 4 4 4 .
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
                        . 4 4 4 4 4 4 4 4 4 4 . 4 4 4 4
                        . . 4 4 4 4 4 4 4 4 . . . 4 4 4
                        . . . . 4 4 4 4 . . . . . . 4 4
                        . . . . . 4 4 4 4 . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        """))
                else:
                    hongryFish.set_image(img("""
                        . . . . . . . 4 4 4 4 . . . . .
                        4 4 . . . . . . 4 4 4 4 . . . .
                        4 4 4 . . . 4 4 4 4 4 4 4 4 . .
                        4 4 4 4 . 4 4 4 4 4 4 4 f 4 4 .
                        4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 4
                        . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
                        . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4
                        . 4 4 4 4 4 4 4 4 4 4 4 f f f f
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4
                        4 4 4 4 . 4 4 4 4 4 4 4 4 4 4 .
                        4 4 4 . . . 4 4 4 4 4 4 4 4 . .
                        4 4 . . . . . . 4 4 4 4 . . . .
                        . . . . . . . 4 4 4 4 . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        """))
            if nomnoms >= LimitBig and nomnoms < fish:
                if FishSize != 2:
                    music.jump_up.play()
                    FishSize = 2
                if hongryFish.vx < 0:
                    hongryFish.set_image(img("""
                        . . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . . . 4 4 4 . . .
                        . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . . . 4 4 4 4 . . .
                        . . . . . . . . 4 4 4 4 4 4 4 4 4 . . . . . . . 4 4 4 4 4 . . .
                        . . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . . 4 4 4 4 4 4 . . .
                        . . . 4 4 1 1 1 4 4 4 4 4 4 4 4 4 4 4 4 4 . 4 4 4 4 4 4 4 . . .
                        . . 4 4 4 1 1 1 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . .
                        . 4 4 4 4 f 1 1 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . .
                        4 4 4 4 4 f 1 1 4 4 4 f 4 4 4 f 4 4 4 4 4 4 4 4 4 4 4 4 . . . .
                        4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 4 f 4 4 4 4 4 4 4 4 4 4 . . . . .
                        4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 4 f 4 4 4 4 4 4 4 4 4 4 . . . . .
                        4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 4 f 4 4 4 4 4 4 4 4 4 4 4 . . . .
                        f f f f f f 4 4 4 4 4 4 f 4 4 4 f 4 4 4 4 4 4 4 4 4 4 4 4 . . .
                        . 4 4 4 4 4 4 4 4 4 4 f 4 4 4 f 4 4 4 4 4 4 4 4 4 4 4 4 4 . . .
                        . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . 4 4 4 4 4 4 4 . . .
                        . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . 4 4 4 4 4 4 . . .
                        . . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . . . 4 4 4 4 4 . . .
                        . . . . . . . . 4 4 4 4 4 4 4 4 4 . . . . . . . . 4 4 4 4 . . .
                        . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . . . . 4 4 4 . . .
                        . . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        """))
                else:
                    hongryFish.set_image(img("""
                        . . . 4 4 4 . . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . . .
                        . . . 4 4 4 4 . . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . .
                        . . . 4 4 4 4 4 . . . . . . . 4 4 4 4 4 4 4 4 4 . . . . . . . .
                        . . . 4 4 4 4 4 4 . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . . .
                        . . . 4 4 4 4 4 4 4 . 4 4 4 4 4 4 4 4 4 4 4 4 4 1 1 1 4 4 . . .
                        . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 1 1 1 4 4 4 . .
                        . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 1 1 f 4 4 4 4 .
                        . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 1 1 f 4 4 4 4 4
                        . . . . . 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 4 4 4 4 4
                        . . . . . 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 4 4 4 4 4
                        . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 4 4 4 4 4
                        . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 f f f f f f
                        . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 .
                        . . . 4 4 4 4 4 4 4 . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . .
                        . . . 4 4 4 4 4 4 . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . .
                        . . . 4 4 4 4 4 . . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . . .
                        . . . 4 4 4 4 . . . . . . . . 4 4 4 4 4 4 4 4 4 . . . . . . . .
                        . . . 4 4 4 . . . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . .
                        . . . . . . . . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        """))
            if nomnoms >= fish:
                if FishSize != 3:
                    music.power_up.play()
                    FishSize = 3
                    controller.move_sprite(hongryFish, 0, 0)
                    hongryFish.set_image(img("""
                        . . . . . . . . . . . . 4 4 4 4 4 4 4 . . . . . . . . . . . . .
                        . . . . . . . . . . . 4 4 4 4 4 4 4 4 4 4 . . . . . . . . . . .
                        4 4 4 4 . . . . . . . . . 4 4 4 4 4 4 4 4 4 . . . . . . . . . .
                        4 4 4 4 4 . . . . . . . . . 4 4 4 4 4 4 4 4 4 . . . . . . . . .
                        4 4 4 4 4 4 . . . . . . . . . 4 4 4 4 4 4 4 4 4 4 . . . . . . .
                        4 4 4 4 4 4 4 . . . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . . .
                        4 4 4 4 4 4 4 4 . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . .
                        4 4 4 4 4 4 4 4 4 . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . .
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 4 . .
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 f 4 4 4 .
                        . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 f 4 4 4 f 4 4 4
                        . . 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 4 4 4 4 4 4 4
                        . . . 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 4 4 4 4 4 4 4
                        . . . 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 4 4 4 2 2 4 4
                        . . 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 f 4 2 2 2 2 4
                        . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 4 f f 2 2 2 2 f
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f 4 4 f 4 4 4 4 4 f f f f f f f
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 f f f f f .
                        4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . .
                        4 4 4 4 4 4 4 4 4 . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . .
                        4 4 4 4 4 4 4 4 . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . .
                        4 4 4 4 4 4 4 . . . . . . 4 4 4 4 4 4 4 4 4 4 4 4 4 4 . . . . .
                        4 4 4 4 4 4 . . . . . . . . 4 4 4 4 4 4 4 4 4 4 4 . . . . . . .
                        4 4 4 4 4 . . . . . . . . . . 4 4 4 4 4 4 4 4 . . . . . . . . .
                        . . . . . . . . . . . . . . 4 4 4 4 4 4 4 4 . . . . . . . . . .
                        . . . . . . . . . . . . 4 4 4 4 4 4 4 4 4 . . . . . . . . . . .
                        . . . . . . . . . . . . . 4 4 4 4 4 4 . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                        """))
                    hongryFish.say("Yum!")
                    FishSize = 3
                    effects.confetti.start_screen_effect()
                    # Sets the win state. After five seconds, if this
                    # block is not called, the player loses.
                    gamejam.win()
        game.on_update(on_on_update7)
        
@namespace
class SpriteKind2:
    Arm = SpriteKind.create()
    Person = SpriteKind.create()
    MovingArm = SpriteKind.create()
    MovingRightArm = SpriteKind.create()
    wall = SpriteKind.create()
    otherWall = SpriteKind.create()
    otherOtherWall = SpriteKind.create()
@namespace
class _juggle:
    def main15():
        raisedRightArm: Sprite = None
        raisedLeftArm: Sprite = None
        ball1: Sprite = None
        leftArm: Sprite = None
        rightArm: Sprite = None
        jugglerMan: Sprite = None
        
        def on_left_pressed3():
            nonlocal raisedLeftArm
            leftArm.destroy()
            raisedLeftArm = sprites.create(img("""
                    4 4 4 . . . . . . .
                    4 4 4 4 . . . . . .
                    4 4 4 4 . . . . . .
                    4 4 4 4 4 . . . . .
                    . . 4 4 4 4 . . . .
                    . . . 4 4 4 4 4 . .
                    . . . . 4 4 4 4 4 .
                    . . . . . . 4 4 4 4
                    . . . . . . . . 4 4
                    """),
                SpriteKind2.MovingArm)
            raisedLeftArm.x -= 11
        controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed3)
        
        
        def on_left_released():
            nonlocal leftArm
            raisedLeftArm.destroy()
            leftArm = sprites.create(img("""
                    . . . . . . . 4 4 4
                    . . . . . . . 4 4 4
                    4 4 . . . . 4 4 4 .
                    4 4 4 . . 4 4 4 4 .
                    4 4 4 4 4 4 4 4 . .
                    4 4 4 4 4 4 4 4 . .
                    . 4 4 4 4 4 . . . .
                    """),
                SpriteKind2.Arm)
            leftArm.x -= 11
            leftArm.y += 6
        controller.left.on_event(ControllerButtonEvent.RELEASED, on_left_released)
        
        
        def on_right_pressed3():
            nonlocal raisedRightArm
            rightArm.destroy()
            raisedRightArm = sprites.create(img("""
                    . . . . . . . 4 4 4
                    . . . . . . 4 4 4 4
                    . . . . . . 4 4 4 4
                    . . . . . 4 4 4 4 4
                    . . . . 4 4 4 4 . .
                    . . . 4 4 4 4 . . .
                    . 4 4 4 4 4 . . . .
                    4 4 4 4 4 . . . . .
                    4 4 4 . . . . . . .
                    """),
                SpriteKind2.MovingRightArm)
            raisedRightArm.x += 9
        controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed3)
        
        
        def on_on_overlap23(sprite25, otherSprite23):
            ball1.set_velocity(12, -60)
            info.change_score_by(1)
            info.start_countdown(0.2)
            gamejam.win()
            music.magic_wand.play()
        sprites.on_overlap(SpriteKind.projectile,
            SpriteKind2.MovingArm,
            on_on_overlap23)
        
        
        def on_right_released():
            nonlocal rightArm
            raisedRightArm.destroy()
            rightArm = sprites.create(img("""
                    4 4 . . . . . . . .
                    4 4 4 . . . . . . .
                    4 4 4 4 . . . . 4 4
                    . 4 4 4 4 . . 4 4 4
                    . . 4 4 4 4 4 4 4 4
                    . . . 4 4 4 4 4 4 4
                    . . . . 4 4 4 4 4 .
                    """),
                SpriteKind2.Arm)
            rightArm.x += 9
            rightArm.y += 6
        controller.right.on_event(ControllerButtonEvent.RELEASED, on_right_released)
        
        
        def on_on_overlap24(sprite26, otherSprite24):
            ball1.set_velocity(15, 50)
        sprites.on_overlap(SpriteKind.projectile,
            SpriteKind2.otherWall,
            on_on_overlap24)
        
        
        def on_on_overlap25(sprite27, otherSprite25):
            ball1.set_velocity(-12, -60)
            info.change_score_by(1)
            music.ba_ding.play()
        sprites.on_overlap(SpriteKind.projectile,
            SpriteKind2.MovingRightArm,
            on_on_overlap25)
        
        
        def on_on_overlap26(sprite28, otherSprite26):
            ball1.destroy()
            jugglerMan.say("You lost :(")
            music.siren.play()
        sprites.on_overlap(SpriteKind.projectile,
            SpriteKind2.otherOtherWall,
            on_on_overlap26)
        
        
        def on_on_overlap27(sprite29, otherSprite27):
            ball1.set_velocity(-15, 50)
        sprites.on_overlap(SpriteKind.projectile, SpriteKind2.wall, on_on_overlap27)
        
        scene.set_background_color(3)
        jugglerMan = sprites.create(img("""
                . . . . a a f . f a a f . f a a . . . .
                . . . a a 2 2 f a a a a f 2 2 a a . . .
                . . . 2 2 2 a b c c c c b a 2 2 2 . . .
                . . . 2 a a c 3 a c c a 3 c a a 2 . . .
                . . . a f 3 3 c a c c a c 3 3 f a . . .
                . . . 5 f a a c c 4 4 c c a a f 5 . . .
                . . . . f a a a 4 4 4 4 a a a f . . . .
                . . . . f a f b f 4 4 f b f a f . . . .
                . . . . f a 4 1 f 4 4 f 1 4 a f . . . .
                . . . . . f f 4 4 2 2 4 4 f f . . . . .
                . . . . . e f e 4 2 2 4 e f e . . . . .
                . . . . e d f b 3 a a 3 b f d e . . . .
                . . . d d d f a a a a a a f d d d . . .
                . . . . . d f a f a a f a f d . . . . .
                . . . . . d f a a a a a a f d . . . . .
                . . . . . . f a f a a f a f . . . . . .
                . . . . . f a 2 2 2 2 2 2 a f . . . . .
                . . . . . f f a a a a a a f f . . . . .
                . . . . . . f f f f f f f f . . . . . .
                . . . . . . c c c c c c c c . . . . . .
                . . . . . . c c c c c c c c . . . . . .
                . . . . . . c c c f f c c c . . . . . .
                . . . . . . c c c . . c c c . . . . . .
                . . f . . . c c c . . c c c . . . f . .
                2 2 f f f . c c c . . c c c . f f f 2 2
                2 2 2 2 f 2 2 2 2 . . 2 2 2 2 f 2 2 2 2
                2 2 2 2 2 2 2 2 2 . . 2 2 2 2 2 2 2 2 2
                """),
            SpriteKind2.Person)
        jugglerMan.y += 3
        jugglerMan.x -= 1
        rightArm = sprites.create(img("""
                4 4 . . . . . . . .
                4 4 4 . . . . . . .
                4 4 4 4 . . . . 4 4
                . 4 4 4 4 . . 4 4 4
                . . 4 4 4 4 4 4 4 4
                . . . 4 4 4 4 4 4 4
                . . . . 4 4 4 4 4 .
                """),
            SpriteKind2.Arm)
        leftArm = sprites.create(img("""
                . . . . . . . 4 4 4
                . . . . . . . 4 4 4
                4 4 . . . . 4 4 4 .
                4 4 4 . . 4 4 4 4 .
                4 4 4 4 4 4 4 4 . .
                4 4 4 4 4 4 4 4 . .
                . 4 4 4 4 4 . . . .
                """),
            SpriteKind2.Arm)
        leftArm.x -= 11
        leftArm.y += 6
        rightArm.x += 9
        rightArm.y += 6
        ball1 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . e e e e . . . . . .
                . . . . e e e e e e 2 2 . . . .
                . . . e e e e e e e e 2 2 . . .
                . . e e e 2 e e e 2 4 5 4 2 . .
                . . e e 2 2 2 2 2 2 4 5 5 2 . .
                . e e 2 2 2 2 2 2 2 2 4 4 2 2 .
                . e e 2 2 2 2 2 2 2 2 2 2 2 2 .
                . e e 2 2 2 2 2 2 2 2 2 2 2 2 .
                . e e 2 2 2 2 2 2 2 2 2 2 2 2 .
                . e e 2 2 2 2 2 2 2 2 2 2 4 2 .
                . . e e 2 2 2 2 2 2 2 2 2 4 . .
                . . e e 2 2 2 2 2 2 2 2 4 2 . .
                . . . e e 2 2 2 2 2 4 4 2 . . .
                . . . . . e e 4 4 4 2 . . . . .
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind.projectile)
        ball1.set_position(94, 10)
        ball1.set_velocity(0, 50)
        bumper = sprites.create(img("""
                3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind2.wall)
        bumper.set_position(88, 8)
        bumper2 = sprites.create(img("""
                3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind2.otherWall)
        bumper2.set_position(72, 8)
        scene.set_background_color(7)
        wall2 = sprites.create(img("""
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . . .
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                . . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                """),
            SpriteKind2.otherOtherWall)
        wall2.set_position(94, 90)
        wall3 = sprites.create(img("""
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . . .
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                . . 7 7 7 7 7 7 7 7 7 7 7 7 7 7 . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                """),
            SpriteKind2.otherOtherWall)
        wall3.set_position(78, 90)
        info.set_score(0)
        game.splash("Right and left arrows", "move right and left arms")
@namespace
class _maze:
    lastDirection = 0
    removedCell = ""
    lastCElls: List[str] = []
    directions: List[number] = []
    curRow = 0
    curCol = 0
    mazeRow: List[number] = []
    direction = 0
    maze: List[List[number]] = []
    myPlayerCol = 0
    myTile: tiles.Tile = None
    myPlayerRow = 0
    gameOver = False
    activateKeys = False
    mySprite2: Sprite = None
    def generateMaze():
        global direction, maze, mazeRow, curCol, curRow, directions, lastCElls, removedCell, lastDirection, myTile, myPlayerCol, myPlayerRow
        direction = -1
        maze = []
        for j in range(8):
            mazeRow = []
            for k in range(10):
                mazeRow.append(0)
            maze.append(mazeRow)
        maze[7][5] = 1
        scene.set_tile_at(scene.get_tile(5, 7), 12)
        curCol = 5
        curRow = 6
        directions = [-1, 1]
        maze[6][5] = 1
        lastCElls = ["r", "r"]
        while curRow >= 1:
            scene.set_tile_at(scene.get_tile(curCol, curRow), 12)
            if randint(0, 2) == 0:
                curRow = curRow - 1
                maze[curRow][curCol] = 1
                removedCell = lastCElls.shift()
                lastCElls.append("r")
            else:
                if lastCElls.index_of("c") == -1:
                    direction = directions[randint(0, 1)]
                    lastDirection = direction
                else:
                    direction = lastDirection
                if curCol + direction >= 0 and curCol + direction <= 9:
                    curCol = curCol + direction
                    maze[curRow][curCol] = 1
                    removedCell = lastCElls.shift()
                    lastCElls.append("c")
        scene.set_tile_at(scene.get_tile(curCol, 0), 12)
        maze[0][curCol] = 1
        myTile = scene.get_tile(5, 7)
        myTile.place(mySprite2)
        myPlayerCol = 5
        myPlayerRow = 7
    def main16():
        global mySprite2, activateKeys, gameOver
        
        def on_down_pressed3():
            global myPlayerRow, myTile, gameOver, activateKeys
            if activateKeys:
                music.play_tone(262, music.beat(BeatFraction.SIXTEENTH))
                if myPlayerRow < 6:
                    myPlayerRow = myPlayerRow + 1
                    myTile = scene.get_tile(myPlayerCol, myPlayerRow)
                    myTile.place(mySprite2)
                    if maze[myPlayerRow][myPlayerCol] == 0:
                        gameOver = True
                        activateKeys = False
                        scene.set_tile(12,
                            img("""
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                """),
                            False)
                        music.wawawawaa.play_until_done()
                        gamejam.win(False)
        controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed3)
        
        
        def on_up_pressed3():
            global myPlayerRow, myTile, gameOver, activateKeys
            if activateKeys:
                music.play_tone(262, music.beat(BeatFraction.SIXTEENTH))
                if myPlayerRow > 0:
                    myPlayerRow = myPlayerRow - 1
                    myTile = scene.get_tile(myPlayerCol, myPlayerRow)
                    myTile.place(mySprite2)
                    if maze[myPlayerRow][myPlayerCol] == 0:
                        gameOver = True
                        activateKeys = False
                        scene.set_tile(12,
                            img("""
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                """),
                            False)
                        music.wawawawaa.play_until_done()
                        gamejam.win(False)
                elif myPlayerRow == 0:
                    gamejam.win(True)
                    music.power_up.play_until_done()
        controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed3)
        
        
        def on_right_pressed4():
            global myPlayerCol, myTile, gameOver, activateKeys
            if activateKeys:
                music.play_tone(262, music.beat(BeatFraction.SIXTEENTH))
                if myPlayerCol < 9:
                    myPlayerCol = myPlayerCol + 1
                    myTile = scene.get_tile(myPlayerCol, myPlayerRow)
                    myTile.place(mySprite2)
                    if maze[myPlayerRow][myPlayerCol] == 0:
                        gameOver = True
                        activateKeys = False
                        scene.set_tile(12,
                            img("""
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                """),
                            False)
                        music.wawawawaa.play_until_done()
                        gamejam.win(False)
        controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed4)
        
        
        def on_left_pressed4():
            global myPlayerCol, myTile, gameOver, activateKeys
            if activateKeys:
                music.play_tone(262, music.beat(BeatFraction.SIXTEENTH))
                if myPlayerCol > 0:
                    myPlayerCol = myPlayerCol - 1
                    myTile = scene.get_tile(myPlayerCol, myPlayerRow)
                    myTile.place(mySprite2)
                    if maze[myPlayerRow][myPlayerCol] == 0:
                        gameOver = True
                        activateKeys = False
                        scene.set_tile(12,
                            img("""
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                c c c c c c c c c c c c c c c c
                                """),
                            False)
                        music.wawawawaa.play_until_done()
                        gamejam.win(False)
        controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed4)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        scene.set_tile(2,
            img("""
                b d d d d d d d d d d d d d d c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                c c c c c c c c c c c c c c c a
                """),
            False)
        scene.set_tile(3,
            img("""
                . . . . . . . . . . . . . . . .
                . . . c c c c c c c . . . . . .
                . . . c c c c c c c c . . . . .
                . . . c c . . . . c c c . . . .
                . . . c c . . . . . c c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . c c c . . .
                . . . c c . . . . c c c . . . .
                . . . c c c c c c c c . . . . .
                . . . c c c c c c c . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile(4,
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . c c c c . . . . . .
                . . . . . c c c c c c . . . . .
                . . . . c c c . . c c c . . . .
                . . . c c c . . . . c c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c c c c c c c c c . . .
                . . . c c c c c c c c c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile(5,
            img("""
                . . . . . . . . . . . . . . . .
                . . . c c c c c c c c . . . . .
                . . . c c c c c c c c c . . . .
                . . . c c . . . . . c c . . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . c c c . . .
                . . . c c c c c c c c c . . . .
                . . . c c c c c c c c . . . . .
                . . . c c . . c c . . . . . . .
                . . . c c . . c c c . . . . . .
                . . . c c . . . c c c . . . . .
                . . . c c . . . . c c c . . . .
                . . . c c . . . . . c c c . . .
                . . . c c . . . . . . c c . . .
                . . . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile(6,
            img("""
                . . . . . . . . . . . . . . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . c c c . . .
                . . . c c . . . . c c c . . . .
                . . . c c . . . c c c . . . . .
                . . . c c . . c c c . . . . . .
                . . . c c . c c c . . . . . . .
                . . . c c c c . . . . . . . . .
                . . . c c c c . . . . . . . . .
                . . . c c . c c c . . . . . . .
                . . . c c . . c c c . . . . . .
                . . . c c . . . c c c . . . . .
                . . . c c . . . . c c c . . . .
                . . . c c . . . . . c c c . . .
                . . . c c . . . . . . c c . . .
                . . . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile(7,
            img("""
                . . . . . . . . . . . . . . . .
                . . . c c . . . . . . c c . . .
                . . . c c c . . . . c c c . . .
                . . . c c c c . . c c c c . . .
                . . . c c c c . . c c c c . . .
                . . . c c c c c c c c c c . . .
                . . . c c . c c c c . c c . . .
                . . . c c . c c c c . c c . . .
                . . . c c . . c c . . c c . . .
                . . . c c . . c c . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . c c . . . . . . c c . . .
                . . . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile(8,
            img("""
                . . . . . . . . . . . . . . . .
                . . . c c c c c c c c c c . . .
                . . . c c c c c c c c c c . . .
                . . . . . . . . . . . c c . . .
                . . . . . . . . . . c c c . . .
                . . . . . . . . . c c c . . . .
                . . . . . . . . c c c . . . . .
                . . . . . . . c c c . . . . . .
                . . . . . . c c c . . . . . . .
                . . . . . c c c . . . . . . . .
                . . . . c c c . . . . . . . . .
                . . . c c c . . . . . . . . . .
                . . . c c . . . . . . . . . . .
                . . . c c c c c c c c c c . . .
                . . . c c c c c c c c c c . . .
                . . . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile(9,
            img("""
                . . . . . . . . . . . . . . . .
                . . . c c c c c c c c c c . . .
                . . . c c c c c c c c c c . . .
                . . . c c . . . . . . . . . . .
                . . . c c . . . . . . . . . . .
                . . . c c . . . . . . . . . . .
                . . . c c . . . . . . . . . . .
                . . . c c c c c c c c c c . . .
                . . . c c c c c c c c c c . . .
                . . . c c . . . . . . . . . . .
                . . . c c . . . . . . . . . . .
                . . . c c . . . . . . . . . . .
                . . . c c . . . . . . . . . . .
                . . . c c c c c c c c c c . . .
                . . . c c c c c c c c c c . . .
                . . . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile_map(img("""
            2 2 2 2 2 2 2 2 2 2
            2 2 2 3 4 5 6 2 2 2
            2 2 2 2 2 2 2 2 2 2
            2 2 2 7 4 8 9 2 2 2
            2 2 2 2 2 2 2 2 2 2
            2 2 2 2 2 2 2 2 2 2
            2 2 2 2 2 2 2 2 2 2
            2 2 2 2 2 2 2 2 2 2
            """))
        game.show_long_text("Memorize the path and exit at the top of the screen.",
            DialogLayout.BOTTOM)
        mySprite2 = sprites.create(img("""
                . . . . . . 5 . 5 . . . . . . .
                . . . . . f 5 5 5 f f . . . . .
                . . . . f 1 5 2 5 1 6 f . . . .
                . . . f 1 6 6 6 6 6 1 6 f . . .
                . . . f 6 6 f f f f 6 1 f . . .
                . . . f 6 f f d d f f 6 f . . .
                . . f 6 f d f d d f d f 6 f . .
                . . f 6 f d 3 d d 3 d f 6 f . .
                . . f 6 6 f d d d d f 6 6 f . .
                . f 6 6 f 3 f f f f 3 f 6 6 f .
                . . f f d 3 5 3 3 5 3 d f f . .
                . . f d d f 3 5 5 3 f d d f . .
                . . . f f 3 3 3 3 3 3 f f . . .
                . . . f 3 3 5 3 3 5 3 3 f . . .
                . . . f f f f f f f f f f . . .
                . . . . . f f . . f f . . . . .
                """),
            SpriteKind.player)
        scene.set_tile(10,
            img("""
                b d d d d d d d d d d d d d d c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                d b b b b b b b b b b b b b b c
                c c c c c c c c c c c c c c c a
                """),
            False)
        scene.set_tile(12,
            img("""
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                c c c c c c c c c c c c c c c c
                """),
            False)
        scene.set_tile_map(img("""
            a a a a a a a a a a
            a a a a a a a a a a
            a a a a a a a a a a
            a a a a a a a a a a
            a a a a a a a a a a
            a a a a a a a a a a
            a a a a a a a a a a
            a a a a a a a a a a
            """))
        activateKeys = False
        gameOver = False
        generateMaze()
        
        def on_update_interval6():
            global activateKeys
            if game.runtime() > 1000 and not (gameOver):
                scene.set_tile(12,
                    img("""
                        b d d d d d d d d d d d d d d c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        d b b b b b b b b b b b b b b c
                        c c c c c c c c c c c c c c c a
                        """),
                    False)
                activateKeys = True
        game.on_update_interval(200, on_update_interval6)
        
@namespace
class _mice:
    def main17():
        projectile5: Sprite = None
        hungry: Sprite = None
        
        def on_on_overlap28(sprite30, otherSprite28):
            otherSprite28.destroy()
            info.change_score_by(1)
            hungry.say("nom")
            # Sets the win state. After five seconds, if this
            # block is not called, the player loses.
            gamejam.win(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap28)
        
        controller.move_sprite(hungry, controller.dy(), controller.dx())
        info.set_score(0)
        effects.blizzard.start_screen_effect(5000)
        scene.set_tile_map(scene.background_image(), TileScale.EIGHT)
        scene.set_background_color(9)
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("Catch!   ", 500)
        hungry = sprites.create(img("""
                . f f . . . . f f . . . . .
                f f f f . . f f f f . . . .
                f d f f f f f f d f . . . .
                f 3 d f f f f d 3 f . . . .
                f d 3 f f f f 3 d f . . . .
                f f 1 1 f f 1 1 f f . . 1 .
                f f 1 6 f f 6 1 f f . 1 f 1
                f f f f f f f f f f . f f f
                f f f f 3 3 f f f b . f f f
                . b b b b b b b b f f f f f
                . f f 1 1 1 1 f f f f f f f
                . f f f 1 1 f f f f f f f .
                . f f f f f f f f f f . . .
                . f f . . f f . . f f . . .
                """),
            SpriteKind.player)
        controller.move_sprite(hungry)
        
        def on_update_interval7():
            nonlocal projectile5
            projectile5 = sprites.create_projectile_from_side(img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . d d . . . . . . . . . . . .
                    . d . d . . d d d d d . . . . .
                    . d . d . d d d d d d d . . . .
                    . d . . . d d d d d f d . . . .
                    . . d . . d d d d d d d 3 . . .
                    . . d d d d d d d d d d . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    . . . . . . . . . . . . . . . .
                    """),
                randint(0, 100),
                randint(0, 100))
        game.on_update_interval(350, on_update_interval7)
        
@namespace
class _race:
    car: Sprite = None
    def main18():
        global car
        
        def on_left_pressed5():
            car.set_image(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . 6 6 6 6 6 6 6 6 . .
                . . . . . 6 c 6 6 6 6 6 6 9 6 .
                . . . . 6 c c 6 6 6 6 6 6 9 c 6
                . . d 6 9 c c 6 9 9 9 9 9 9 c c
                . d 6 6 9 c b 8 8 8 8 8 8 8 6 c
                . 6 6 6 9 b 8 8 b b b 8 b b 8 6
                . 6 6 6 6 6 8 b b b b 8 b b b 8
                . 6 6 6 6 8 6 6 6 6 6 8 6 6 6 8
                . 6 d d 6 8 f 8 8 8 f 8 8 8 8 8
                . d d 6 8 8 8 f 8 8 f 8 8 8 8 8
                . 8 8 8 8 8 8 8 f f f 8 8 8 8 8
                . 8 8 8 8 f f f 8 8 8 8 f f f f
                . . . 8 f f f f f 8 8 f f f f f
                . . . . f f f f . . . . f f f .
                . . . . . . . . . . . . . . . .
                """))
        controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed5)
        
        
        def on_right_pressed5():
            car.set_image(img("""
                . . . . . . . . . . . . . . . .
                . . . . 6 6 6 6 6 6 6 6 . . . .
                . . . 6 9 6 6 6 6 6 6 c 6 . . .
                . . 6 c 9 6 6 6 6 6 6 c c 6 . .
                . 6 c c 9 9 9 9 9 9 6 c c 9 6 d
                . 6 c 6 8 8 8 8 8 8 8 b c 9 6 6
                . 6 6 8 b b 8 b b b 8 8 b 9 6 6
                . 6 8 b b b 8 b b b b 8 6 6 6 6
                . 8 8 6 6 6 8 6 6 6 6 6 8 6 6 6
                . 8 8 8 8 8 8 f 8 8 8 f 8 6 d d
                . 8 8 8 8 8 8 f 8 8 f 8 8 8 6 d
                . 8 8 8 8 8 8 f f f 8 8 8 8 8 8
                . 8 f f f f 8 8 8 8 f f f 8 8 8
                . . f f f f f 8 8 f f f f f 8 .
                . . . f f f . . . . f f f f . .
                . . . . . . . . . . . . . . . .
                """))
        controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed5)
        
        
        def on_up_pressed4():
            car.set_image(img("""
                . . . . . . 8 8 c c 8 8 . . . .
                . . . . . 8 6 6 6 6 6 6 8 . . .
                . . . . 6 c 6 6 6 6 6 6 c 6 . .
                . . . 8 6 c 9 6 6 6 6 6 c 6 8 .
                . . . f 6 6 9 6 6 6 6 6 c 6 f .
                . . . f 6 6 9 6 6 6 6 6 6 6 f .
                . . . f 6 6 9 6 6 6 6 6 6 6 f .
                . . . f 6 c 6 9 9 6 6 6 c 6 f .
                . . . 8 6 c 8 c c c c 8 c 6 8 .
                . . . 8 6 8 c b b b b c 8 6 8 .
                . . . 8 6 8 b b b b b b 8 6 8 .
                . . . 8 8 8 8 8 8 8 8 8 8 8 8 .
                . . . f 8 d 8 8 8 8 8 8 d 8 f .
                . . . f 8 6 d 8 8 8 8 d 6 8 f .
                . . . f f 8 8 8 8 8 8 8 8 f f .
                . . . . f f . . . . . . f f . .
                """))
        controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed4)
        
        
        def on_down_pressed4():
            car.set_image(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . 6 6 6 6 6 6 . . . .
                . . . . . 6 6 9 9 6 6 6 6 . . .
                . . . . . c 9 6 6 6 6 6 c . . .
                . . . . 6 c 9 6 6 6 6 6 c 6 . .
                . . . 8 6 c 9 6 6 6 6 6 c 6 8 .
                . . . f 6 c 9 6 6 6 6 6 c 6 f .
                . . . f 8 c 6 6 6 6 6 6 c 8 f .
                . . . f 6 c 6 b b b b 6 c 6 f .
                . . . 8 6 6 b c c c c b 6 6 8 .
                . . . 8 8 b c c c c c c b 8 8 .
                . . . f 8 9 9 9 9 9 9 9 9 8 f .
                . . . f 8 d 6 6 6 6 6 6 d 8 f .
                . . . . 6 d d 6 6 6 6 d d 6 f .
                . . . . f 6 d 6 6 6 6 d 6 f . .
                . . . . . 8 6 6 6 6 6 6 8 . . .
                """))
        controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed4)
        
        
        def on_on_overlap29(sprite31, otherSprite29):
            otherSprite29.destroy()
            music.ba_ding.play()
            if len(sprites.all_of_kind(SpriteKind.enemy)) == 0:
                gamejam.win()
                effects.confetti.start_screen_effect(2000)
        sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap29)
        
        car = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . 6 6 6 6 6 6 6 6 . . . .
                . . . 6 9 6 6 6 6 6 6 c 6 . . .
                . . 6 c 9 6 6 6 6 6 6 c c 6 . .
                . 6 c c 9 9 9 9 9 9 6 c c 9 6 d
                . 6 c 6 8 8 8 8 8 8 8 b c 9 6 6
                . 6 6 8 b b 8 b b b 8 8 b 9 6 6
                . 6 8 b b b 8 b b b b 8 6 6 6 6
                . 8 8 6 6 6 8 6 6 6 6 6 8 6 6 6
                . 8 8 8 8 8 8 f 8 8 8 f 8 6 d d
                . 8 8 8 8 8 8 f 8 8 f 8 8 8 6 d
                . 8 8 8 8 8 8 f f f 8 8 8 8 8 8
                . 8 f f f f 8 8 8 8 f f f 8 8 8
                . . f f f f f 8 8 f f f f f 8 .
                . . . f f f . . . . f f f f . .
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind.player)
        flag1 = sprites.create(img("""
                5 5 d d d d d d d d d d d d d d
                5 5 d d d d d d d d d d d d d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 1 1 f f 1 1 f f 1 1 f f d d
                4 4 1 1 f f 1 1 f f 1 1 f f d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                """),
            SpriteKind.enemy)
        flag2 = sprites.create(img("""
                5 5 d d d d d d d d d d d d d d
                5 5 d d d d d d d d d d d d d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 1 1 f f 1 1 f f 1 1 f f d d
                4 4 1 1 f f 1 1 f f 1 1 f f d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 f f 1 1 f f 1 1 f f 1 1 d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                4 4 d d d d d d d d d d d d d d
                """),
            SpriteKind.enemy)
        controller.move_sprite(car)
        scene.set_tile_map(img("""
            f 8 8 8 f f 8 8 8 f
            2 8 8 8 f f 8 8 8 4
            2 8 8 8 8 8 8 8 8 4
            2 f f f 8 8 f f f 4
            2 f f f 6 8 f f f 4
            2 8 8 8 8 8 8 8 8 4
            2 8 8 8 f f 8 8 8 4
            f 8 8 8 f f 8 8 8 f
            """))
        scene.set_background_color(14)
        scene.set_tile(15,
            img("""
                b d d d d d d c b d d d d d d c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b b d b b b b b b b
                c c c c c c b a c c c c c c b a
                b d d d d d d c b d d d d d d c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b c d b b b b b b c
                d b b b b b b b d b b b b b b b
                c c c c c c b a b c c c c c c a
                """),
            True)
        scene.set_tile(6,
            img("""
                d d d d d d d d d d d d d d d d
                d d d 1 1 d d d d d d d d b d d
                d d d 1 1 d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d b d d d d d d b b d d d d d
                d d d d d d d d d b b d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d b d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d b d d d
                d d d d d d 1 d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d b d
                """),
            False)
        scene.set_tile(8,
            img("""
                d d d d d d d d d d d d d d d d
                d d d 1 1 d d d d d d d d b d d
                d d d 1 1 d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d b d d d d d d b b d d d d d
                d d d d d d d d d b b d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d b d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d b d d d
                d d d d d d 1 d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d b d
                """),
            False)
        scene.set_tile(2,
            img("""
                d d d d d d d d d d d d d d d d
                d d d 1 1 d d d d d d d d b d d
                d d d 1 1 d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d b d d d d d d b b d d d d d
                d d d d d d d d d b b d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d b d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d b d d d
                d d d d d d 1 d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d b d
                """),
            False)
        scene.set_tile(4,
            img("""
                d d d d d d d d d d d d d d d d
                d d d 1 1 d d d d d d d d b d d
                d d d 1 1 d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d b d d d d d d b b d d d d d
                d d d d d d d d d b b d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d b d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d d d d d
                1 1 d d d d d d d d d d b d d d
                d d d d d d 1 d d d d d d d d d
                d d d d d d d d d d d d d d d d
                d d d d d d d d d d d d d d b d
                """),
            False)
        scene.place_on_random_tile(car, 6)
        scene.place_on_random_tile(flag1, 2)
        scene.place_on_random_tile(flag2, 4)
        # Splash instruction text for the player.
        gamejam.show_instruction("Get 2 flags", 1000)
@namespace
class _duckrace:
    def main19():
        
        def on_on_overlap30(sprite32, otherSprite30):
            otherSprite30.destroy()
            # Sets the win state. After five seconds, if this
            # block is not called, the player loses.
            gamejam.win()
        sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap30)
        
        
        def on_hit_tile(sprite33):
            gamejam.win()
        scene.on_hit_tile(SpriteKind.player, 14, on_hit_tile)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.show_instruction("Go!", 500)
        mySprite3 = sprites.create(img("""
                . . . . . . . . . . b 5 b . . .
                . . . . . . . . . b 5 b . . . .
                . . . . . . b b b b b b . . . .
                . . . . . b b 5 5 5 5 5 b . . .
                . . . . b b 5 d 1 f 5 d 4 c . .
                . . . . b 5 5 1 f f d d 4 4 4 b
                . . . . b 5 5 d f b 4 4 4 4 b .
                . . . b d 5 5 5 5 4 4 4 4 b . .
                . b b d d d 5 5 5 5 5 5 5 b . .
                b d d d b b b 5 5 5 5 5 5 5 b .
                c d d b 5 5 d c 5 5 5 5 5 5 b .
                c b b d 5 d c d 5 5 5 5 5 5 b .
                c b 5 5 b c d d 5 5 5 5 5 5 b .
                b b c c c d d d 5 5 5 5 5 d b .
                . . . . c c d d d 5 5 5 b b . .
                . . . . . . c c c c c b b . . .
                """),
            SpriteKind.player)
        controller.move_sprite(mySprite3, 300, 300)
        scene.set_background_color(9)
        scene.set_tile_map(img("""
            1 1 5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . f . . . . f . . . . . . . . . . . . . . . . . . . . . . e e
            1 1 5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . f . . . . f . . . . . . . . . . . . . . . . . . . . . . e e
            1 1 5 . . . . . . . . . . . . . 8 . . . . . . . . . . . . . . . . . f . . . . f . . . . . . . . . . . . . . . . . . . . . . e e
            1 1 5 . . . . . . . . . . . . . f . . . . . . . 8 . . . . . . . . . 2 . . . . 2 . . . . . . . . . . . . . . . . . . . . . . e e
            1 1 5 . . . . . . . . . . . . . f . . . . . . . f . . . . . . . . . . . . . . . . . . . . . . . . . . 8 . . . . . . . . . . e e
            1 1 5 . . . . . . . . . . . . . f . . . . . . . f . . . . . . . . . . . . . . . . . . . . . . . . . . f . . . . . . . . . . e e
            1 1 5 . . . . . . . . . . . . . f . . . . . . . f . . . . . . . . . . . . . . . . . . . . . . . . . . f . . . . . . . . . . e e
            1 1 5 . . . . . . . . . . . . . f . . . . . . . f . . . . . . . . . . . . . . . . . . . . . . . . . . f . . . . . . . . . . e e
            """))
        scene.set_tile(15,
            img("""
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                """),
            True)
        scene.set_tile(8,
            img("""
                . . 5 5 5 5 5 5 5 5 5 5 5 5 . .
                . 5 5 5 5 5 5 5 5 5 5 5 5 5 5 .
                5 5 5 5 7 7 7 7 7 7 7 7 5 5 5 5
                5 5 5 7 7 7 7 7 7 7 7 7 7 5 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                """),
            True)
        scene.set_tile(2,
            img("""
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 7 7 7 7 7 7 7 7 7 7 7 7 5 5
                5 5 5 7 7 7 7 7 7 7 7 7 7 5 5 5
                5 5 5 5 7 7 7 7 7 7 7 7 5 5 5 5
                . 5 5 5 5 5 5 5 5 5 5 5 5 5 5 .
                . . 5 5 5 5 5 5 5 5 5 5 5 5 . .
                """),
            True)
        scene.set_tile(14,
            img("""
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                f f f f f 1 1 1 1 1 1 f f f f f
                f f f f f 1 1 1 1 1 1 f f f f f
                f f f f f 1 1 1 1 1 1 f f f f f
                f f f f f 1 1 1 1 1 1 f f f f f
                f f f f f 1 1 1 1 1 1 f f f f f
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                1 1 1 1 1 f f f f f f 1 1 1 1 1
                """),
            True)
        scene.set_tile(5,
            img("""
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2
                """),
            False)
        scene.set_tile(1,
            img("""
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                """),
            False)
        scene.camera_follow_sprite(mySprite3)
        scene.place_on_random_tile(mySprite3, 1)
@namespace
class _spell:
    def main20():
        currLetter = 0
        letters: List[Image] = []
        letter: Sprite = None
        hungry2: Sprite = None
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(False)
        # Splash instruction text for the player.
        gamejam.show_instruction("Spell Jam!", 750)
        scene.set_background_color(8)
        hungry2 = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . 5 f 5 f 5 . . f . . . f
                . . . f 5 f 5 f 5 f . . f . f .
                . . 5 f 5 f 5 f 5 f 5 . . f . .
                . f 5 f 5 f 5 f 5 f 5 . 5 5 5 .
                . f 5 f 5 f 5 f 5 f 5 5 5 5 8 5
                f f 5 f 5 f 5 f 5 f 5 5 5 5 5 5
                f f 5 f 5 f 5 f 5 f 5 5 5 5 5 5
                . f 5 f 5 f 5 f 5 f 5 5 2 5 5 5
                . f 5 f 5 f 5 f 5 f 5 5 5 2 2 5
                . . 5 f 5 f 5 f 5 f 5 . 5 5 5 .
                . . . f 5 f 5 f 5 f . . . . . .
                . . . . 5 f 5 f 5 . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind.player)
        letter = sprites.create(img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            SpriteKind.food)
        controller.move_sprite(hungry2)
        letters = [img("""
                . . . . . . . . . . . . . . 5 5
                . . . . . . . . . . . . . . 5 5
                . . . . . . . . . . . . . . 5 5
                . . . . . . . . . . . . . . 5 5
                . . . . . . . . . . . . . . 5 5
                . . . . . . . . . . . . . . 5 5
                . . . . . . . . . . . . . . 5 5
                . . . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                """),
            img("""
                . . 5 5 5 5 5 5 5 5 5 5 5 5 . .
                . . 5 5 5 5 5 5 5 5 5 5 5 5 . .
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                """),
            img("""
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 5 5 . . . . . . . . 5 5 5 5
                5 5 5 5 . . . . . . . . 5 5 5 5
                5 5 . . 5 5 . . . . 5 5 . . 5 5
                5 5 . . 5 5 . . . . 5 5 . . 5 5
                5 5 . . . . 5 5 5 5 . . . . 5 5
                5 5 . . . . 5 5 5 5 . . . . 5 5
                5 5 . . . . . 5 5 . . . . . 5 5
                5 5 . . . . . 5 5 . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                5 5 . . . . . . . . . . . . 5 5
                """),
            img("""
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                . . . . . . 5 5 5 . . . . . . .
                """)]
        currLetter = 0
        letter.set_image(letters[currLetter])
        letter.set_position(randint(8, 152), randint(8, 112))
        
        def on_on_overlap31(sprite34, otherSprite31):
            nonlocal currLetter
            music.ba_ding.play()
            currLetter += 1
            if currLetter >= len(letters):
                currLetter = 0
                effects.confetti.start_screen_effect(3000)
                # Sets the win state. After five seconds, if this
                # block is not called, the player loses.
                gamejam.win()
            letter.set_image(letters[currLetter])
            letter.set_position(randint(8, 152), randint(8, 112))
        sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap31)
        
@namespace
class _sunrun:
    def main21():
        
        def on_on_destroyed3(sprite35):
            scene.set_tile_map(img("""
                1 1 1 d d f f f f f f f f 1 f f f f f f f f f 1 f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f
                1 1 d 1 1 d f f f 1 f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f
                d 1 1 1 1 1 d f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f e e e
                d 1 1 d d 1 d f f f f f f f f f f f f 1 f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f e e e e e e e 6 6 2
                e e e d 1 1 1 d f f f f 1 f f f f f e e e e e e e f f f f f f f f f e e e e e e f f f f f f f f f e e e e e 6 6 6 6 6 6 6 6 6 6
                6 6 6 e e e e e f f f f f f f f e e 6 6 6 6 9 6 6 e e e e e e e e e 6 6 6 6 6 6 e e e e e e e e e 6 6 6 6 6 6 6 6 6 2 6 3 6 6 6
                6 6 6 9 6 6 6 6 e e e e e e e e 6 6 6 6 6 6 6 6 6 6 6 6 6 9 6 6 6 6 6 6 6 6 6 6 6 6 6 6 3 6 6 2 6 6 6 6 6 2 6 6 6 6 6 6 6 2 6 6
                6 6 6 6 6 6 6 6 9 6 6 6 6 6 6 6 6 6 6 9 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6 3 2 6 6 6 6 6 6 6 6 6 6 6 3 6 6 6 6 6 6 6 6 6
                """))
        sprites.on_destroyed(SpriteKind.player, on_on_destroyed3)
        
        
        def on_on_overlap32(sprite36, otherSprite32):
            game.over(False)
        sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap32)
        
        
        def on_on_overlap33(sprite37, otherSprite33):
            gamejam.win(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.player, on_on_overlap33)
        
        projectile6: Sprite = None
        scene.set_tile_map(img("""
            1 3 1 f f f f f f f f f f 1 f f f f f f f f f 1 f f f f f f f f f f 9 9 9 9 9 1 1 1 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 5 5 5 5
            d 1 d f f f f f f 1 f f f f f f f f f f f f f f f f f f f f f f f f 9 9 9 1 1 1 1 1 1 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 5 5 5 5
            c . b f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f f 9 9 9 9 9 9 9 9 9 9 9 9 9 9 1 1 1 9 9 9 9 9 9 9 9 9 5 5 5 5
            f f f f f f f f f f f f f f f f f f f 1 f f f f f f f f f f f f f f 9 9 9 9 9 9 9 9 9 9 9 9 1 1 1 1 1 1 9 9 9 9 9 9 9 9 4 5 5 5
            e e e f f f f f f f f f 1 f f f f f e e e e e e e f f f f f f f f f 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 a a a a a a a a a a
            6 6 6 e e e e e f f f f f f f f e e 6 6 6 6 8 6 6 e e e e e e e e e a a a a a a 9 9 9 9 9 9 9 9 9 a a a a a 7 7 7 7 2 7 7 7 7 7
            6 6 6 8 6 6 6 6 e e e e e e e e 6 6 6 6 6 6 6 6 6 6 6 6 6 8 6 6 6 6 7 2 7 7 7 7 a a a a a a a a a 7 7 7 7 2 7 7 7 7 7 7 7 2 7 7
            6 6 6 6 6 6 6 6 8 6 6 6 6 6 6 6 6 6 6 8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 7 7 7 7 7 7 7 7 2 7 7 7 7 7 2 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
            """))
        dude = sprites.create(img("""
                . . . f f 5 5 5 5 5 5 5 5 5 5 5 5 5 . . . .
                . . f 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 . . .
                . . f 5 5 5 5 5 d d d d d d d d d d 5 5 . .
                . f 5 5 5 5 d e e e e d e e e e d d d 5 . .
                . f 5 5 d d d d d d e d e d d d d d d 5 . .
                . f 5 5 d d d f f f d d d f f f d d d 5 . .
                . f 5 f d d d d f f d d d d f f d d d . . .
                . . f f d d d d d d d d d d d d d d d . . .
                . . . f d d d d d d d d d d d d d d d . . .
                . . . f d f d d e e e d e e e d d e d . . .
                . . . . f d f e e e 2 2 2 e e e e d . . . .
                . . . . . f f f e e e e e e e e d . . . . .
                . . f f f 8 8 f f e e e e e e 8 8 8 8 8 . .
                . f 8 8 8 8 8 8 8 f e e e e 8 8 8 8 8 8 8 .
                f 8 8 8 8 f 8 8 8 f e e e e 8 8 8 f 8 8 8 8
                f 8 8 8 8 8 f 8 8 f e e e e 8 8 f 8 8 8 8 8
                f 8 8 8 8 8 f 8 8 8 f e e 8 8 8 f 8 8 8 8 8
                f 8 8 f 8 8 f f f f f e e f f f f 8 8 f 8 8
                f 8 f 8 8 f 8 8 8 f 8 f 8 f 8 8 8 f f 8 8 8
                f 8 f 8 8 8 f 8 f 8 f f f 8 f 8 f 8 f 8 8 8
                f 8 f 8 8 8 8 8 f f 8 f 8 f f 8 8 8 f 8 8 8
                . d b d d f 8 f f 8 f f f 8 f f 8 8 d d b d
                . d d b d f 8 8 f f 8 f 8 f f 8 8 8 d b d d
                . b d d d f 8 8 f 8 f f f 8 f 8 8 8 d d d b
                . d b d d f 8 8 8 f 8 8 8 f 8 8 . . d d b d
                . d b d d . f 7 7 7 7 7 7 7 7 7 . . d d b d
                . d d d d . f 7 7 7 7 f 7 7 7 7 . . d d d d
                . b b b b . f 7 7 7 7 f 7 7 7 7 . . b b b b
                . . . . . . f 7 7 7 7 f 7 7 7 7 . . . . . .
                . . . . . . f 7 7 7 7 f 7 7 7 7 . . . . . .
                . . . . . . f 7 e e e f 7 e e e . . . . . .
                . . . . . . f e e e e f e e e e . . . . . .
                """),
            SpriteKind.player)
        Sun = sprites.create(img("""
                . . . . . . f f f f f f . . . . . . .
                . . . . f f f f f f f f f f . . . . .
                . . . f f f f f f f f f f f f . . . .
                . . . f f . . . . . . . . . f f . . .
                . . f f . . . . . . . . . . . f f . .
                . . f . . . . . . . . . . . . . f . .
                . f f . . . . . . . . . . . . . f f .
                . f . . . . . . . . . . . . . . . f .
                f f . . . . . . . . . . . . . . . f f
                f f . . . . . . . . . . . . . . . f f
                f . . . . . . . . . . . . . . . . . f
                f . . . . . . . . . . . . . . . . . f
                f . . . . . . . . . . . . . . . . . f
                f . . . . . . . . . . . . . . . . . f
                . . . . . . . . . . . . . . . . . . f
                """),
            SpriteKind.player)
        sun2 = sprites.create(Sun.image.clone(), SpriteKind.player)
        sun3 = sprites.create(img("""
                . f . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . f f . . . . . . . . . . . . . . . . . . . . . . . . . . . f .
                . . f f . . . . . . . . . . . . . . . . . . . . . . . . . f f .
                . . . f f f . . . . . . . . . . . . . . . . . . . . . f f f . .
                . . . . . . f f f f f . . . . . . . . . . . . . f f f . . . . .
                . . . . . . . . . . f f f f f f f f f f f f f f f . . . . . . .
                """),
            SpriteKind.player)
        mySprite22 = sprites.create(img("""
                . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . 2 2 2 2 2 2 2 . . . . . . . . c . . . .
                . . . . . . . . . 2 2 2 2 2 1 1 1 1 1 2 2 . . . . . b b b b . .
                . . . . . . . 2 2 2 2 2 2 1 1 1 d d 1 1 1 2 . . . . . b b b b .
                . . . . . . 2 2 2 2 2 2 2 1 f 1 1 1 d 1 d 2 . . . . . b b b b .
                . . . . . 2 2 2 2 2 2 2 2 2 1 f f f 1 1 1 f 2 . . . . b b b b b
                . . . . 2 2 2 2 2 2 2 2 2 2 1 1 f f f 1 f f 2 . . . . b b b b b
                . . . 2 2 2 2 2 2 2 2 2 2 2 2 2 1 f f 1 f f 2 . . . . c b b b b
                . . . 2 2 2 2 . . . 2 2 2 2 2 2 1 1 1 1 1 1 2 . . . . c . b b b
                . . . 2 2 2 . . . . . 2 2 2 2 2 2 d 1 d 1 d 2 . . . . c . . b b
                . . 2 2 2 . . . . . . . 2 2 2 2 2 d 2 d 2 d 2 . . . . c . . b b
                . . 2 2 2 . . . . . . . . 2 2 2 2 2 2 2 2 2 2 . . . d d 1 . . b
                . . 2 2 . . . . . . . . . 2 2 2 2 2 2 2 . . . . . 1 1 d 1 . . b
                . . 2 2 . . . . . . . . 2 2 2 2 2 2 2 2 . . . . 1 1 1 d 1 . . b
                . . 2 . . . . . . . . 2 2 2 2 2 2 2 2 2 2 . . 1 1 1 . c . . . b
                . . 2 . . . . . . . . 2 2 2 2 2 2 2 2 2 2 1 d 1 1 . . c . . . b
                . . 2 . . . . . . . . 2 2 2 2 2 2 2 2 2 d 1 1 d . . . c . . . .
                . . . . . . . . . . 2 2 2 2 2 2 2 2 d d . d . . . . . c . . . .
                . . . . . . . . . . 2 2 2 d d d d d d 1 d . . . . . . c . . . .
                . . . . . . . . . 2 2 2 1 1 d . . . . 1 . d . . . . . c . . . .
                . . . . . . . . . 2 2 2 1 d . . . . 1 1 d . . . . . . c . . . .
                . . . . . . . . 2 2 2 2 1 1 d 1 1 1 . 1 . d . . . . . c . . . .
                . . . . . . . . 2 2 2 2 1 d . . . . 1 1 d . . . . . . c . . . .
                . . . . . . . . 2 2 2 2 1 1 d 1 1 1 . 1 . . . . . . . c . . . .
                . . . . . . . . 2 2 2 2 1 d . . . . 1 . . . . . . . . c . . . .
                . . . . . . . 2 2 2 2 2 1 . d 1 1 1 2 . . . . . . . . c . . . .
                . . . . . . . 2 2 2 2 2 2 2 2 2 2 2 2 . . . . . . . . c . . . .
                . . . . . . 2 2 2 2 2 2 2 2 2 2 . 2 2 2 . . . . . . . c . . . .
                . . . . . . 2 . 2 2 2 2 2 2 2 . . . . 2 2 2 . . . . c c c . . .
                . . . . . 2 . 2 2 . 2 . 2 2 2 2 2 . . . . 2 . . . . c c c . . .
                . . . . 2 2 . 2 . . 2 . . . . . 2 2 2 . . . 2 . . . . c . . . .
                . . . . . . . . . . . . . . . . . . 2 . . . . . . . . . . . . .
                """),
            SpriteKind.enemy)
        mySprite22.follow(dude)
        dude.set_position(110, 79)
        Sun.set_position(1015, 30)
        sun2.set_position(980, 30)
        sun3.set_position(998, 50)
        mySprite22.set_position(15, 65)
        controller.move_sprite(dude, 200, 100)
        controller.move_sprite(mySprite22, 200, 150)
        scene.camera_follow_sprite(dude)
        scene.set_tile(14,
            img("""
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f 6 f f f f f 6 f f 6 f f f f f
                f 6 f f 6 f f 6 f f 6 f f f 6 f
                6 6 f f 6 f 6 6 f f 6 6 f f 6 f
                6 6 6 6 6 6 6 6 6 6 6 6 f 6 6 6
                """),
            False)
        scene.set_tile(10,
            img("""
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9
                9 7 9 9 9 9 9 7 9 9 7 9 9 9 9 9
                9 7 9 9 7 9 9 7 9 9 7 9 9 9 7 9
                7 7 9 9 7 9 7 7 9 9 7 7 9 9 7 9
                7 7 7 7 7 7 7 7 7 7 7 7 9 7 7 7
                """),
            False)
        scene.set_tile(11,
            img("""
                1 1 1 1 1 1 1 1 1 1 1 f f 1 1 1
                1 1 1 1 1 1 1 1 1 1 f 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 f 1 1 1 1 .
                1 1 1 1 1 1 1 1 1 f 1 1 1 1 1 .
                1 1 1 1 1 1 1 1 f f 1 1 1 1 . .
                1 1 1 1 1 1 f f f 1 1 1 1 1 . .
                f 1 1 1 f f f f f 1 1 1 1 . . .
                f f 1 f f f f f 1 1 1 1 1 . . .
                f f f f f f f f 1 1 1 1 . . . .
                f f f f f f f 1 1 1 1 . . . . .
                f f f f f f f 1 1 1 . . . . . .
                f f f f f 1 1 1 1 . . . . . . .
                1 1 1 1 1 1 1 1 . . . . . . . .
                1 1 1 1 1 1 . . . . . . . . . .
                1 1 1 1 . . . . . . . . . . . .
                1 1 . . . . . . . . . . . . . .
                """),
            False)
        scene.set_tile(3,
            img("""
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                d d d 1 1 1 1 1 1 1 1 1 1 d d d
                1 1 d d 1 1 1 1 1 1 1 1 d d 1 1
                1 1 1 d d d 1 1 1 1 1 d d 1 1 1
                1 1 1 1 1 d 1 1 1 1 d 1 1 1 1 1
                1 1 1 1 1 1 d 1 1 d 1 1 1 1 1 1
                """),
            False)
        scene.set_tile(13,
            img("""
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 d d f f f 1 1 1 1 1 1 1
                1 1 1 d f f f f f f f 1 1 1 1 1
                1 1 d f f f f f f f f f 1 1 1 1
                1 1 d f f f f f f f f f 1 1 1 1
                1 d f f f f f f f f f f f 1 1 1
                1 d f f f f f f f f f f f 1 1 1
                1 d f f f f f f f f f f f 1 1 1
                1 d f f f f f f f f f f f 1 1 1
                1 d f f f f f f f f f f f 1 1 1
                1 d f f f f f f f f f f f 1 1 1
                1 d f f f f f f f f f f f 1 1 1
                1 1 d f f f f f f f f f 1 1 1 1
                1 1 1 d f f f f f f f 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                """),
            False)
        scene.set_tile(12,
            img("""
                f 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 f 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 f 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 f 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 f f 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 f f f 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 f f f f f 1 1 1 f 1 1 1
                1 1 1 1 f f f f f f 1 f f f 1 f
                1 1 1 1 1 f f f f f f f f f f f
                1 1 1 1 1 1 f f f f f f f f f f
                1 1 1 1 1 1 1 f f f f f f f f f
                1 1 1 1 1 1 1 1 1 f f f f f f f
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                """),
            False)
        scene.set_tile(0,
            img("""
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                f 1 1 1 f 1 1 1 f 1 1 1 f 1 1 1
                f f 1 f f f 1 f f f 1 f f f 1 f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                f f f f f f f f f f f f f f f f
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
                """),
            False)
        scene.set_tile(8,
            img("""
                6 6 8 6 6 6 6 6 6 6 6 6 8 6 6 6
                6 6 8 6 6 6 9 9 9 6 6 6 8 6 6 6
                6 6 6 6 6 9 a a a 9 6 6 6 6 6 6
                6 6 6 6 9 a a 8 a a 9 6 6 6 6 6
                6 8 6 6 6 9 a a a 9 6 6 6 6 6 6
                6 8 6 6 6 6 9 9 9 6 6 6 6 6 8 6
                6 8 6 6 6 6 6 c 6 6 6 6 6 8 6 6
                6 8 6 6 6 6 6 c 6 8 6 6 6 8 6 6
                6 6 6 6 6 6 6 c 6 8 6 6 6 8 6 6
                6 6 6 6 6 6 6 c 6 6 6 6 6 8 6 6
                6 6 8 6 6 6 8 c 8 6 6 6 6 6 6 6
                6 6 8 6 8 6 6 c 6 6 8 6 6 6 6 6
                6 8 6 6 6 8 6 c 6 8 6 6 6 6 6 6
                6 8 6 8 6 6 8 c 8 6 6 8 6 8 6 6
                6 8 6 6 8 8 6 6 6 8 8 6 6 8 6 6
                6 6 6 6 6 6 6 6 6 6 6 6 6 8 6 6
                """),
            True)
        scene.set_tile(2,
            img("""
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 6 7 7 7 2 2 2 7 7 7 7 7 7 7
                7 7 6 7 7 2 5 5 5 2 7 7 7 7 7 7
                6 7 7 7 2 5 5 4 5 5 2 7 7 6 7 7
                7 6 7 7 7 2 5 5 5 2 7 7 6 7 7 7
                7 6 7 7 7 7 2 2 2 7 7 7 6 7 7 7
                7 6 7 7 7 7 7 c 7 7 7 7 6 7 7 7
                7 7 7 7 6 7 7 c 7 7 7 7 7 7 7 7
                7 7 6 7 6 7 7 c 7 7 6 7 7 7 7 7
                7 6 7 7 6 7 7 c 7 7 6 7 7 7 7 7
                7 6 7 7 7 7 6 c 6 7 7 7 7 7 7 7
                7 6 7 7 6 7 7 c 7 7 6 7 7 6 7 7
                7 6 7 7 7 6 7 c 7 6 7 7 7 7 6 7
                7 7 7 6 7 7 6 c 6 7 7 6 7 7 6 7
                7 7 7 7 6 6 7 7 7 6 6 7 7 7 6 7
                7 7 7 7 7 7 7 7 7 7 7 7 7 7 6 7
                """),
            True)
        scene.set_tile(4,
            img("""
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                5 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                9 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                9 5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                9 9 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                9 9 5 5 5 5 5 5 5 5 5 5 5 5 5 5
                9 9 9 5 5 5 5 5 5 5 5 5 5 5 5 5
                9 9 9 9 5 5 5 5 5 5 5 5 5 5 5 5
                9 9 9 9 9 5 5 5 5 5 5 5 5 5 5 5
                9 9 9 9 9 9 5 5 5 5 5 5 5 5 5 5
                9 9 9 9 9 9 9 9 5 5 5 5 5 5 5 5
                9 9 9 9 9 9 9 9 9 9 5 5 5 5 5 5
                """),
            False)
        scene.set_tile(6,
            img("""
                6 6 8 6 6 6 6 6 6 6 6 6 6 6 6 6
                6 6 8 6 6 6 6 6 6 6 8 6 6 6 6 6
                6 6 8 6 6 6 6 6 6 6 8 6 6 6 6 8
                6 6 6 6 8 6 6 6 6 6 6 6 6 6 6 8
                6 8 6 6 8 6 6 6 8 6 6 6 8 6 6 8
                6 8 6 6 8 6 6 6 6 8 6 6 8 6 6 6
                6 8 6 6 6 6 6 6 6 8 6 6 8 6 6 6
                6 6 6 6 6 6 6 6 6 8 6 6 6 6 6 6
                8 6 6 6 6 6 6 6 6 6 6 6 6 6 6 6
                8 6 6 6 6 8 6 8 6 6 6 6 6 6 6 6
                6 8 6 6 8 6 6 8 6 6 6 6 8 6 8 6
                6 8 6 6 8 6 6 8 6 6 6 8 6 6 8 6
                6 8 6 6 8 6 6 6 6 8 6 8 6 6 8 6
                6 8 6 6 8 6 6 6 6 8 6 8 6 6 8 6
                6 6 6 6 8 6 6 8 6 8 6 8 6 6 8 6
                6 6 6 6 6 6 6 8 6 8 6 6 6 6 6 6
                """),
            True)
        scene.set_tile(7,
            img("""
                7 7 6 7 7 7 7 7 7 7 7 7 7 7 7 7
                7 7 6 7 7 7 7 7 7 7 6 7 7 7 7 7
                7 7 6 7 7 7 7 7 7 7 6 7 7 7 7 6
                7 7 7 7 6 7 7 7 7 7 7 7 7 7 7 6
                7 6 7 7 6 7 7 7 6 7 7 7 6 7 7 6
                7 6 7 7 6 7 7 7 7 6 7 7 6 7 7 7
                7 6 7 7 7 7 7 7 7 6 7 7 6 7 7 7
                7 7 7 7 7 7 7 7 7 6 7 7 7 7 7 7
                6 7 7 7 7 7 7 7 7 7 7 7 7 7 7 7
                6 7 7 7 7 6 7 6 7 7 7 7 7 7 7 7
                7 6 7 7 6 7 7 6 7 7 7 7 6 7 6 7
                7 6 7 7 6 7 7 6 7 7 7 6 7 7 6 7
                7 6 7 7 6 7 7 7 7 6 7 6 7 7 6 7
                7 6 7 7 6 7 7 7 7 6 7 6 7 7 6 7
                7 7 7 7 6 7 7 6 7 6 7 6 7 7 6 7
                7 7 7 7 7 7 7 6 7 6 7 7 7 7 7 7
                """),
            True)
        
        def on_update_interval8():
            nonlocal projectile6
            if game.runtime() >= 1000:
                projectile6 = sprites.create_projectile_from_sprite(img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . 1 1 1 1 . . . . . . . .
                        . . . . . . . . 1 1 1 . . . . .
                        1 1 1 1 1 1 1 1 . . . 1 1 . . .
                        . . . . . . . 1 1 1 . . 1 1 . .
                        . . . . . . . . . 1 1 . . 1 . .
                        . . . . . . . . . . 1 . . 1 . .
                        . . . . . . . . . 1 1 . 1 . . .
                        . . . . . . . . 1 1 . . 1 . . .
                        . . . 1 1 1 1 1 . . . 1 . . . .
                        . . . . . . . . . 1 1 . . . . .
                        . . . . . . . . . . . . . . . .
                        . . . . . . . . . . . . . . . .
                        """),
                    mySprite22,
                    210,
                    0)
        game.on_update_interval(500, on_update_interval8)
        
@namespace
class _survival:
    def main22():
        projectile7: Sprite = None
        
        def on_on_overlap34(sprite38, otherSprite34):
            otherSprite34.destroy()
            music.jump_down.play()
            info.change_life_by(-1)
        sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap34)
        
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        # Splash instruction text for the player.
        gamejam.show_instruction("SURVIVE", 500)
        info.set_life(3)
        scene.set_tile_map(img("""
            7 7 7 7 7 7 7 7 7 7
            7 7 7 7 7 7 7 7 7 7
            7 7 7 7 7 7 7 7 7 7
            7 7 7 7 7 7 7 7 7 7
            7 7 7 7 7 7 7 7 7 7
            7 7 7 7 7 7 7 7 7 7
            7 7 7 7 7 7 7 7 7 7
            7 7 7 7 7 7 7 7 7 7
            """))
        PC = sprites.create(img("""
                . 2 . . . . 2 .
                . . 2 2 2 2 . .
                . . 2 5 5 2 . .
                . . 2 5 5 2 . .
                . . 2 2 2 2 . .
                . 2 . . . . 2 .
                2 . . . . . . 2
                2 . . . . . . 2
                """),
            SpriteKind.player)
        controller.move_sprite(PC)
        scene.camera_follow_sprite(PC)
        NPC1 = sprites.create(img("""
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                """),
            SpriteKind.enemy)
        NPC2 = sprites.create(img("""
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                """),
            SpriteKind.enemy)
        NPC3 = sprites.create(img("""
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                """),
            SpriteKind.enemy)
        NPC4 = sprites.create(img("""
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d f f d f 8 f f f 8
                8 f f f 8 f d d d d f 8 f f f 8
                8 8 8 8 8 f f f f f f 8 8 8 8 8
                f f f f f 8 8 8 8 8 8 f f f f f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f d d d f 8 f f f f 8 f d d d f
                f f f f f 8 8 8 8 8 8 f f f f f
                """),
            SpriteKind.enemy)
        NPC1.set_position(22, 100)
        NPC2.set_position(25, 20)
        NPC3.set_position(136, 23)
        NPC4.set_position(137, 99)
        
        def on_update_interval9():
            gamejam.win(True)
        game.on_update_interval(5000, on_update_interval9)
        
        
        def on_update_interval10():
            nonlocal projectile7
            music.pew_pew.play()
            projectile7 = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . .
                    . . . . . . . .
                    . . . 2 2 . . .
                    . . 2 2 2 2 . .
                    . . 2 2 2 2 . .
                    . . . 2 2 . . .
                    . . . . . . . .
                    . . . . . . . .
                    """),
                NPC1,
                50,
                50)
            projectile7.follow(PC)
            projectile7 = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . .
                    . . . . . . . .
                    . . . 2 2 . . .
                    . . 2 2 2 2 . .
                    . . 2 2 2 2 . .
                    . . . 2 2 . . .
                    . . . . . . . .
                    . . . . . . . .
                    """),
                NPC2,
                50,
                50)
            projectile7.follow(PC)
            projectile7 = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . .
                    . . . . . . . .
                    . . . 2 2 . . .
                    . . 2 2 2 2 . .
                    . . 2 2 2 2 . .
                    . . . 2 2 . . .
                    . . . . . . . .
                    . . . . . . . .
                    """),
                NPC3,
                50,
                50)
            projectile7.follow(PC)
            projectile7 = sprites.create_projectile_from_sprite(img("""
                    . . . . . . . .
                    . . . . . . . .
                    . . . 2 2 . . .
                    . . 2 2 2 2 . .
                    . . 2 2 2 2 . .
                    . . . 2 2 . . .
                    . . . . . . . .
                    . . . . . . . .
                    """),
                NPC4,
                50,
                50)
            projectile7.follow(PC)
        game.on_update_interval(1000, on_update_interval10)
        
@namespace
class _tap:
    def main23():
        projectile8: Sprite = None
        beer: Sprite = None
        tapper: Sprite = None
        
        def on_button_pressed3():
            nonlocal projectile8
            animation.run_image_animation(tapper,
                [img("""
                        . . . . 4 4 4 4 . . . . . .
                        . . . . 4 2 2 4 . . . . . .
                        . . . . 4 4 4 4 . . . . . .
                        . . . . . 4 4 4 4 . . . . .
                        . . . . . . 4 4 4 4 . . . .
                        . . . . . . . 4 4 4 4 . . .
                        b b b . . . . . 4 4 4 4 4 .
                        b b b . . . . . . 4 4 4 4 .
                        b b b . . . . . . 8 8 8 8 8
                        b b b . . . . . . 8 8 8 8 8
                        b b b b b b b b b 8 8 8 8 8
                        b b b b b b b b b 8 8 8 8 8
                        b b b . . . . . . . . . . .
                        b b b . . . . . . . . . . .
                        b b b . . . . . . . . . . .
                        b b b . . . . . . . . . . .
                        """),
                    img("""
                        . . . . . . . . . 4 4 4 4 .
                        . . . . . . . . . 4 2 2 4 .
                        . . . . . . . . . 4 4 4 4 .
                        . . . . . . . . . 4 4 4 4 .
                        . . . . . . . . . . 4 4 4 .
                        . . . . . . . . . . 4 4 4 .
                        b b b . . . . . . . 4 4 4 .
                        b b b . . . . . . . 4 4 4 .
                        b b b . . . . . . 8 8 8 8 8
                        b b b . . . . . . 8 8 8 8 8
                        b b b b b b b b b 8 8 8 8 8
                        b b b b b b b b b 8 8 8 8 8
                        b b b . . . . . . . . . . .
                        b b b . . . . . . . . . . .
                        b b b . . . . . . . . . . .
                        b b b . . . . . . . . . . .
                        """)],
                100,
                False)
            animation.run_image_animation(beer,
                [img("""
                        f . . . . . . f
                        f . . . 1 . . f
                        f . 1 1 1 1 1 f
                        f 1 1 1 8 1 1 f
                        f 5 5 5 5 5 5 f
                        f 5 5 5 2 f 5 f
                        f 5 5 5 5 5 5 f
                        . f f f f f f .
                        """),
                    img("""
                        . . 1 1 1 1 1 1
                        . 1 9 9 1 1 9 1
                        f 5 5 5 5 5 9 f
                        f 5 5 5 5 5 5 f
                        f 5 f 5 5 5 5 f
                        f 5 2 f 2 5 5 f
                        f 5 5 2 f 2 5 f
                        f 5 5 5 5 f 5 f
                        f 5 5 5 5 5 5 f
                        . f f f f f f .
                        """),
                    img("""
                        f . . . . . . f
                        f . . . . . . f
                        f . . . . . . f
                        f . . . . . . f
                        f . . . . . . f
                        f . . . . . . f
                        f . . . . . . f
                        . f f f f f f .
                        """)],
                100,
                False)
            projectile8 = sprites.create_projectile_from_sprite(img("""
                    . . 1 1 1 1 1 1
                    . 1 9 9 1 1 9 1
                    f 5 5 5 5 5 9 f
                    f 5 5 5 5 5 5 f
                    f 5 f 5 5 5 5 f
                    f 5 2 f 2 5 5 f
                    f 5 5 2 f 2 5 f
                    f 5 5 5 5 f 5 f
                    f 5 5 5 5 5 5 f
                    . f f f f f f .
                    """),
                beer,
                50,
                0)
        controller.any_button.on_event(ControllerButtonEvent.PRESSED, on_button_pressed3)
        
        
        def on_on_overlap35(sprite39, otherSprite35):
            otherSprite35.destroy()
            info.change_score_by(1)
            if info.score() == 10:
                # Sets the win state. After five seconds, if this
                # block is not called, the player loses.
                gamejam.win(True)
        sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap35)
        
        scene.set_background_color(13)
        # The debug loop block will automatically loop the
        # game after five seconds.
        gamejam.set_debug(True)
        thirsty = sprites.create(img("""
                . . . . . . . . . . . . . . f f f . . . . . . .
                . . . . . . . . . . . . . f 2 f f f f f . . . .
                . . . . . . . . . . . f f 2 2 e e e e e f f . .
                . . . . . . . . . . f f 2 2 2 e e e e e e f f .
                . . . . . . . . . . f e e e e f f f e e e e f .
                . . . . . . . . . f e 2 2 2 2 e e e f f f f f .
                . . . . . . . . . f 2 e f f f f f 2 2 2 e f f f
                . . c c . . . . . f f f e e e f f f f f f f f f
                . . c d c c . . . f e e 4 4 f b b e 4 4 e f e f
                . . c c d d c c . . f e d d f b b 4 d 4 e e f .
                . . . . c d d d c e e f d d d d d 4 e e e f . .
                . . . . . c c d c d d e e 2 2 2 2 2 2 2 f . . .
                . . . . . . c c c d d 4 4 e 5 4 4 4 4 4 f . . .
                . . . . . . . . . e e e e f f f f f f f f . . .
                . . . . . . . . . . . . . f f . . . f f f . . .
                """),
            SpriteKind.player)
        thirsty.set_position(130, 61)
        info.set_score(0)
        tapper = sprites.create(img("""
                . . . . . . . . . 4 4 4 4 .
                . . . . . . . . . 4 4 4 4 .
                . . . . . . . . . 4 4 4 4 .
                . . . . . . . . . 4 4 4 4 .
                . . . . . . . . . . 4 4 4 .
                . . . . . . . . . . 4 4 4 .
                b b b . . . . . . . 4 4 4 .
                b b b . . . . . . . 4 4 4 .
                b b b . . . . . . 8 8 8 8 8
                b b b . . . . . . 8 8 8 8 8
                b b b b b b b b b 8 8 8 8 8
                b b b b b b b b b 8 8 8 8 8
                b b b . . . . . . . . . . .
                b b b . . . . . . . . . . .
                b b b . . . . . . . . . . .
                b b b . . . . . . . . . . .
                """),
            SpriteKind.food)
        tapper.set_position(18, 47)
        beer = sprites.create(img("""
                f . . . . . . f
                f . . . . . . f
                f . . . . . . f
                f . . . . . . f
                f . . . . . . f
                f . . . . . . f
                f . . . . . . f
                . f f f f f f .
                """),
            SpriteKind.food)
        beer.set_position(23, 60)
        # Splash instruction text for the player.
        gamejam.show_instruction("TAP", 500)