@namespace
class SpriteKind:
    Schatz = SpriteKind.create()
    F = SpriteKind.create()
    S = SpriteKind.create()

def on_up_pressed():
    animation.run_image_animation(Herbert,
        [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . f f f f f 2 2 f f f f f . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e 2 f 2 f f 2 f 2 e f . .
                . . f f f 2 2 e e 2 2 f f f . .
                . f f e f 2 f e e f 2 f e f f .
                . f e e f f e e e e f e e e f .
                . . f e e e e e e e e e e f . .
                . . . f e e e e e e e e f . . .
                . . e 4 f f f f f f f f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 4 4 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . . f f f f 2 2 f f f f . . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e 2 f 2 f f f 2 f e f . .
                . . f f f 2 f e e 2 2 f f f . .
                . . f e 2 f f e e 2 f e e f . .
                . f f e f f e e e f e e e f f .
                . f f e e e e e e e e e e f f .
                . . . f e e e e e e e e f . . .
                . . . e f f f f f f f f 4 e . .
                . . . 4 f 2 2 2 2 2 e d d 4 . .
                . . . e f f f f f f e e 4 . . .
                . . . . f f f . . . . . . . . .
                """),
            img("""
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . f f f f f 2 2 f f f f f . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e 2 f 2 f f 2 f 2 e f . .
                . . f f f 2 2 e e 2 2 f f f . .
                . f f e f 2 f e e f 2 f e f f .
                . f e e f f e e e e f e e e f .
                . . f e e e e e e e e e e f . .
                . . . f e e e e e e e e f . . .
                . . e 4 f f f f f f f f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 4 4 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . . f f f f 2 2 f f f f . . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e f 2 f f f 2 f 2 e f . .
                . . f f f 2 2 e e f 2 f f f . .
                . . f e e f 2 e e f f 2 e f . .
                . f f e e e f e e e f f e f f .
                . f f e e e e e e e e e e f f .
                . . . f e e e e e e e e f . . .
                . . e 4 f f f f f f f f e . . .
                . . 4 d d e 2 2 2 2 2 f 4 . . .
                . . . 4 e e f f f f f f e . . .
                . . . . . . . . . f f f . . . .
                """)],
        200,
        False)
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)

def on_on_overlap(sprite, otherSprite):
    info.change_life_by(-1)
    tiles.place_on_random_tile(F2, sprites.castle.tile_grass3)
    tiles.place_on_random_tile(S2, sprites.castle.tile_grass3)
sprites.on_overlap(SpriteKind.player, SpriteKind.F, on_on_overlap)

def on_left_pressed():
    animation.run_image_animation(Herbert,
        [img("""
                . . . . . . . . . . . . . . . .
                . . . . . f f f f f f . . . . .
                . . . . f 2 f e e e e f f . . .
                . . . f 2 2 2 f e e e e f f . .
                . . . f e e e e f f e e e f . .
                . . f e 2 2 2 2 e e f f f f . .
                . . f 2 e f f f f 2 2 2 e f . .
                . . f f f e e e f f f f f f f .
                . . f e e 4 4 f b e 4 4 e f f .
                . . f f e d d f 1 4 d 4 e e f .
                . f d d f d d d d 4 e e e f . .
                . f b b f e e e 4 e e f . . . .
                . f b b e d d 4 2 2 2 f . . . .
                . . f b e d d e 4 4 4 f f . . .
                . . . f f e e f f f f f f . . .
                . . . . f f f . . . f f . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . f f f f f f . . . . .
                . . . . f 2 f e e e e f f . . .
                . . . f 2 2 2 f e e e e f f . .
                . . . f e e e e f f e e e f . .
                . . f e 2 2 2 2 e e f f f f . .
                . . f 2 e f f f f 2 2 2 e f . .
                . . f f f e e e f f f f f f f .
                . . f e e 4 4 f b e 4 4 e f f .
                . . . f e d d f 1 4 d 4 e e f .
                . . . . f d d d e e e e e f . .
                . . . . f e 4 e d d 4 f . . . .
                . . . . f 2 2 e d d e f . . . .
                . . . f f 5 5 f e e f f f . . .
                . . . f f f f f f f f f f . . .
                . . . . f f f . . . f f . . . .
                """),
            img("""
                . . . . . f f f f f f . . . . .
                . . . . f 2 f e e e e f f . . .
                . . . f 2 2 2 f e e e e f f . .
                . . . f e e e e f f e e e f . .
                . . f e 2 2 2 2 e e f f f f . .
                . . f 2 e f f f f 2 2 2 e f . .
                . . f f f e e e f f f f f f f .
                . . f e e 4 4 f b e 4 4 e f f .
                . . f f e d d f 1 4 d 4 e e f .
                . f d d f d d d d 4 e e e f . .
                . f b b f e e e 4 e e f f . . .
                . f b b e d d 4 2 2 2 f . . . .
                . . f b e d d e 2 2 2 e . . . .
                . . . f f e e f 4 4 4 f . . . .
                . . . . . f f f f f f . . . . .
                . . . . . . . f f f . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d e e e e e f . . .
                . . . f e 4 e d d 4 f . . . . .
                . . . f 2 2 e d d e f . . . . .
                . . f f 5 5 f e e f f f . . . .
                . . f f f f f f f f f f . . . .
                . . . f f f . . . f f . . . . .
                """)],
        200,
        False)
controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)

def on_down_pressed():
    animation.run_image_animation(Herbert,
        [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . . f e 2 f f f f f f 2 e f . .
                . . f f f f e e e e f f f f . .
                . f f e f b f 4 4 f b f e f f .
                . f e e 4 1 f d d f 1 4 e e f .
                . . f e e d d d d d d e e f . .
                . . . f e e 4 4 4 4 e e f . . .
                . . e 4 f 2 2 2 2 2 2 f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . f f e 2 f f f f f f 2 e f f .
                . f f f f f e e e e f f f f f .
                . . f e f b f 4 4 f b f e f . .
                . . f e 4 1 f d d f 1 4 e f . .
                . . . f e 4 d d d d 4 e f e . .
                . . f e f 2 2 2 2 e d d 4 e . .
                . . e 4 f 2 2 2 2 e d d e . . .
                . . . . f 4 4 5 5 f e e . . . .
                . . . . f f f f f f f . . . . .
                . . . . f f f . . . . . . . . .
                """),
            img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . . f e 2 f f f f f f 2 e f . .
                . . f f f f e e e e f f f f . .
                . f f e f b f 4 4 f b f e f f .
                . f e e 4 1 f d d f 1 4 e e f .
                . . f e e d d d d d d e e f . .
                . . . f e e 4 4 4 4 e e f . . .
                . . e 4 f 2 2 2 2 2 2 f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f e e 2 2 2 2 2 2 e f f . .
                . f f e 2 f f f f f f 2 e f f .
                . f f f f f e e e e f f f f f .
                . . f e f b f 4 4 f b f e f . .
                . . f e 4 1 f d d f 1 4 e f . .
                . . e f e 4 d d d d 4 e f . . .
                . . e 4 d d e 2 2 2 2 f e f . .
                . . . e d d e 2 2 2 2 f 4 e . .
                . . . . e e f 5 5 4 4 f . . . .
                . . . . . f f f f f f f . . . .
                . . . . . . . . . f f f . . . .
                """)],
        200,
        False)
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)

def on_left_released():
    animation.run_image_animation(F2,
        [img("""
                . . f f f . . . . . . . . f f f
                . f f c c . . . . . . f c b b c
                f f c c . . . . . . f c b b c .
                f c f c . . . . . . f b c c c .
                f f f c c . c c . f c b b c c .
                f f c 3 c c 3 c c f b c b b c .
                f f b 3 b c 3 b c f b c c b c .
                . c b b b b b b c b b c c c . .
                . c 1 b b b 1 b b c c c c . . .
                c b b b b b b b b b c c . . . .
                c b c b b b c b b b b f . . . .
                f b 1 f f f 1 b b b b f c . . .
                f b b b b b b b b b b f c c . .
                . f b b b b b b b b c f . . . .
                . . f b b b b b b c f . . . . .
                . . . f f f f f f f . . . . . .
                """),
            img("""
                . . f f f . . . . . . . . . . .
                f f f c c . . . . . . . . f f f
                f f c c . . c c . . . f c b b c
                f f c 3 c c 3 c c f f b b b c .
                f f b 3 b c 3 b c f b b c c c .
                . c b b b b b b c f b c b c c .
                . c b b b b b b c b b c b b c .
                c b 1 b b b 1 b b b c c c b c .
                c b b b b b b b b c c c c c . .
                f b c b b b c b b b b f c . . .
                f b 1 f f f 1 b b b b f c c . .
                . f b b b b b b b b c f . . . .
                . . f b b b b b b c f . . . . .
                . . . f f f f f f f . . . . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . c c . . c c . . . . . . . .
                . . c 3 c c 3 c c c . . . . . .
                . c b 3 b c 3 b c c c . . . . .
                . c b b b b b b b b f f . . . .
                c c b b b b b b b b f f . . . .
                c b 1 b b b 1 b b c f f f . . .
                c b b b b b b b b f f f f . . .
                f b c b b b c b c c b b b . . .
                f b 1 f f f 1 b f c c c c . . .
                . f b b b b b b f b b c c . . .
                c c f b b b b b c c b b c . . .
                c c c f f f f f f c c b b c . .
                . c c c . . . . . . c c c c c .
                . . c c c . . . . . . . c c c c
                . . . . . . . . . . . . . . . .
                """),
            img("""
                . f f f . . . . . . . . f f f .
                f f c . . . . . . . f c b b c .
                f c c . . . . . . f c b b c . .
                c f . . . . . . . f b c c c . .
                c f f . . . . . f f b b c c . .
                f f f c c . c c f b c b b c . .
                f f f c c c c c f b c c b c . .
                . f c 3 c c 3 b c b c c c . . .
                . c b 3 b c 3 b b c c c c . . .
                c c b b b b b b b b c c . . . .
                c b 1 b b b 1 b b b b f c . . .
                f b b b b b b b b b b f c c . .
                f b c b b b c b b b b f . . . .
                . f 1 f f f 1 b b b c f . . . .
                . . f b b b b b b c f . . . . .
                . . . f f f f f f f . . . . . .
                """)],
        100,
        True)
controller.left.on_event(ControllerButtonEvent.RELEASED, on_left_released)

def on_right_pressed():
    animation.run_image_animation(Herbert,
        [img("""
                . . . . . . . . . . . . . . . .
                . . . . . f f f f f f . . . . .
                . . . f f e e e e f 2 f . . . .
                . . f f e e e e f 2 2 2 f . . .
                . . f e e e f f e e e e f . . .
                . . f f f f e e 2 2 2 2 e f . .
                . . f e 2 2 2 f f f f e 2 f . .
                . f f f f f f f e e e f f f . .
                . f f e 4 4 e b f 4 4 e e f . .
                . f e e 4 d 4 1 f d d e f . . .
                . . f e e e e e d d d f . . . .
                . . . . f 4 d d e 4 e f . . . .
                . . . . f e d d e 2 2 f . . . .
                . . . f f f e e f 5 5 f f . . .
                . . . f f f f f f f f f f . . .
                . . . . f f . . . f f f . . . .
                """),
            img("""
                . . . . . f f f f f f . . . . .
                . . . f f e e e e f 2 f . . . .
                . . f f e e e e f 2 2 2 f . . .
                . . f e e e f f e e e e f . . .
                . . f f f f e e 2 2 2 2 e f . .
                . . f e 2 2 2 f f f f e 2 f . .
                . f f f f f f f e e e f f f . .
                . f f e 4 4 e b f 4 4 e e f . .
                . f e e 4 d 4 1 f d d e f f . .
                . . f e e e 4 d d d d f d d f .
                . . . f f e e 4 e e e f b b f .
                . . . . f 2 2 2 4 d d e b b f .
                . . . . e 2 2 2 e d d e b f . .
                . . . . f 4 4 4 f e e f f . . .
                . . . . . f f f f f f . . . . .
                . . . . . . f f f . . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . f f f f f f . . . . .
                . . . f f e e e e f 2 f . . . .
                . . f f e e e e f 2 2 2 f . . .
                . . f e e e f f e e e e f . . .
                . . f f f f e e 2 2 2 2 e f . .
                . . f e 2 2 2 f f f f e 2 f . .
                . f f f f f f f e e e f f f . .
                . f f e 4 4 e b f 4 4 e e f . .
                . f e e 4 d 4 1 f d d e f . . .
                . . f e e e e e d d d f . . . .
                . . . . f 4 d d e 4 e f . . . .
                . . . . f e d d e 2 2 f . . . .
                . . . f f f e e f 5 5 f f . . .
                . . . f f f f f f f f f f . . .
                . . . . f f . . . f f f . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . f f f f f f . . . . .
                . . . f f e e e e f 2 f . . . .
                . . f f e e e e f 2 2 2 f . . .
                . . f e e e f f e e e e f . . .
                . . f f f f e e 2 2 2 2 e f . .
                . . f e 2 2 2 f f f f e 2 f . .
                . f f f f f f f e e e f f f . .
                . f f e 4 4 e b f 4 4 e e f . .
                . f e e 4 d 4 1 f d d e f f . .
                . . f e e e 4 d d d d f d d f .
                . . . . f e e 4 e e e f b b f .
                . . . . f 2 2 2 4 d d e b b f .
                . . . f f 4 4 4 e d d e b f . .
                . . . f f f f f f e e f f . . .
                . . . . f f . . . f f f . . . .
                """)],
        200,
        False)
controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)

def on_left_repeated():
    animation.run_image_animation(S2,
        [img("""
                . . . . c c c c c c . . . . . .
                . . . c 6 7 7 7 7 6 c . . . . .
                . . c 7 7 7 7 7 7 7 7 c . . . .
                . c 6 7 7 7 7 7 7 7 7 6 c . . .
                . c 7 c 6 6 6 6 c 7 7 7 c . . .
                . f 7 6 f 6 6 f 6 7 7 7 f . . .
                . f 7 7 7 7 7 7 7 7 7 7 f . . .
                . . f 7 7 7 7 6 c 7 7 6 f c . .
                . . . f c c c c 7 7 6 f 7 7 c .
                . . c 7 2 7 7 7 6 c f 7 7 7 7 c
                . c 7 7 2 7 7 c f c 6 7 7 6 c c
                c 1 1 1 1 7 6 f c c 6 6 6 c . .
                f 1 1 1 1 1 6 6 c 6 6 6 6 f . .
                f 6 1 1 1 1 1 6 6 6 6 6 c f . .
                . f 6 1 1 1 1 1 1 6 6 6 f . . .
                . . c c c c c c c c c f . . . .
                """),
            img("""
                . . . c c c c c c . . . . . . .
                . . c 6 7 7 7 7 6 c . . . . . .
                . c 7 7 7 7 7 7 7 7 c . . . . .
                c 6 7 7 7 7 7 7 7 7 6 c . . . .
                c 7 c 6 6 6 6 c 7 7 7 c . . . .
                f 7 6 f 6 6 f 6 7 7 7 f . . . .
                f 7 7 7 7 7 7 7 7 7 7 f . . . .
                . f 7 7 7 7 6 c 7 7 6 f . . . .
                . . f c c c c 7 7 6 f c c c . .
                . . c 6 2 7 7 7 f c c 7 7 7 c .
                . c 6 7 7 2 7 7 c f 6 7 7 7 7 c
                . c 1 1 1 1 7 6 6 c 6 6 6 c c c
                . c 1 1 1 1 1 6 6 6 6 6 6 c . .
                . c 6 1 1 1 1 1 6 6 6 6 6 c . .
                . . c 6 1 1 1 1 1 7 6 6 c c . .
                . . . c c c c c c c c c c . . .
                """)],
        100,
        True)
controller.left.on_event(ControllerButtonEvent.REPEATED, on_left_repeated)

def on_right_released():
    animation.run_image_animation(F2,
        [img("""
                f f f . . . . . . . . f f f . .
                c b b c f . . . . . . c c f f .
                . c b b c f . . . . . . c c f f
                . c c c b f . . . . . . c f c f
                . c c b b c f . c c . c c f f f
                . c b b c b f c c 3 c c 3 c f f
                . c b c c b f c b 3 c b 3 b f f
                . . c c c b b c b b b b b b c .
                . . . c c c c b b 1 b b b 1 c .
                . . . . c c b b b b b b b b b c
                . . . . f b b b b c b b b c b c
                . . . c f b b b b 1 f f f 1 b f
                . . c c f b b b b b b b b b b f
                . . . . f c b b b b b b b b f .
                . . . . . f c b b b b b b f . .
                . . . . . . f f f f f f f . . .
                """),
            img("""
                . . . . . . . . . . . f f f . .
                f f f . . . . . . . . c c f f f
                c b b c f . . . c c . . c c f f
                . c b b b f f c c 3 c c 3 c f f
                . c c c b b f c b 3 c b 3 b f f
                . c c b c b f c b b b b b b c .
                . c b b c b b c b b b b b b c .
                . c b c c c b b b 1 b b b 1 b c
                . . c c c c c b b b b b b b b c
                . . . c f b b b b c b b b c b f
                . . c c f b b b b 1 f f f 1 b f
                . . . . f c b b b b b b b b f .
                . . . . . f c b b b b b b f . .
                . . . . . . f f f f f f f . . .
                . . . . . . . . . . . . . . . .
                . . . . . . . . . . . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . . . c c . . c c . .
                . . . . . . c c c 3 c c 3 c . .
                . . . . . c c c b 3 c b 3 b c .
                . . . . f f b b b b b b b b c .
                . . . . f f b b b b b b b b c c
                . . . f f f c b b 1 b b b 1 b c
                . . . f f f f b b b b b b b b c
                . . . b b b c c b c b b b c b f
                . . . c c c c f b 1 f f f 1 b f
                . . . c c b b f b b b b b b f .
                . . . c b b c c b b b b b f c c
                . . c b b c c f f f f f f c c c
                . c c c c c . . . . . . c c c .
                c c c c . . . . . . . c c c . .
                . . . . . . . . . . . . . . . .
                """),
            img("""
                . f f f . . . . . . . . f f f .
                . c b b c f . . . . . . . c f f
                . . c b b c f . . . . . . c c f
                . . c c c b f . . . . . . . f c
                . . c c b b f f . . . . . f f c
                . . c b b c b f c c . c c f f f
                . . c b c c b f c c c c c f f f
                . . . c c c b c b 3 c c 3 c f .
                . . . c c c c b b 3 c b 3 b c .
                . . . . c c b b b b b b b b c c
                . . . c f b b b b 1 b b b 1 b c
                . . c c f b b b b b b b b b b f
                . . . . f b b b b c b b b c b f
                . . . . f c b b b 1 f f f 1 f .
                . . . . . f c b b b b b b f . .
                . . . . . . f f f f f f f . . .
                """)],
        100,
        True)
controller.right.on_event(ControllerButtonEvent.RELEASED, on_right_released)

def on_on_overlap2(sprite2, otherSprite2):
    game.game_over(True)
    game.set_game_over_effect(True, effects.confetti)
sprites.on_overlap(SpriteKind.player, SpriteKind.Schatz, on_on_overlap2)

def on_on_overlap3(sprite3, otherSprite3):
    global Schatz2
    sprites.destroy(Y)
    Schatz2 = sprites.create(img("""
            . . b b b b b b b b b b b b . .
            . b e 4 4 4 4 4 4 4 4 4 4 e b .
            b e 4 4 4 4 4 4 4 4 4 4 4 4 e b
            b e 4 4 4 4 4 4 4 4 4 4 4 4 e b
            b e 4 4 4 4 4 4 4 4 4 4 4 4 e b
            b e e 4 4 4 4 4 4 4 4 4 4 e e b
            b e e e e e e e e e e e e e e b
            b e e e e e e e e e e e e e e b
            b b b b b b b d d b b b b b b b
            c b b b b b b c c b b b b b b c
            c c c c c c b c c b c c c c c c
            b e e e e e c b b c e e e e e b
            b e e e e e e e e e e e e e e b
            b c e e e e e e e e e e e e c b
            b b b b b b b b b b b b b b b b
            . b b . . . . . . . . . . b b .
            """),
        SpriteKind.Schatz)
    tiles.place_on_random_tile(Schatz2, sprites.castle.tile_dark_grass3)
sprites.on_overlap(SpriteKind.player, SpriteKind.food, on_on_overlap3)

def on_right_repeated():
    animation.run_image_animation(S2,
        [img("""
                . . . . . . c c c c c c . . . .
                . . . . . c 6 7 7 7 7 6 c . . .
                . . . . c 7 7 7 7 7 7 7 7 c . .
                . . . c 6 7 7 7 7 7 7 7 7 6 c .
                . . . c 7 7 7 c 6 6 6 6 c 7 c .
                . . . f 7 7 7 6 f 6 6 f 6 7 f .
                . . . f 7 7 7 7 7 7 7 7 7 7 f .
                . . c f 6 7 7 c 6 7 7 7 7 f . .
                . c 7 7 f 6 7 7 c c c c f . . .
                c 7 7 7 7 f c 6 7 7 7 2 7 c . .
                c c 6 7 7 6 c f c 7 7 2 7 7 c .
                . . c 6 6 6 c c f 6 7 1 1 1 1 c
                . . f 6 6 6 6 c 6 6 1 1 1 1 1 f
                . . f c 6 6 6 6 6 1 1 1 1 1 6 f
                . . . f 6 6 6 1 1 1 1 1 1 6 f .
                . . . . f c c c c c c c c c . .
                """),
            img("""
                . . . . . . . c c c c c c . . .
                . . . . . . c 6 7 7 7 7 6 c . .
                . . . . . c 7 7 7 7 7 7 7 7 c .
                . . . . c 6 7 7 7 7 7 7 7 7 6 c
                . . . . c 7 7 7 c 6 6 6 6 c 7 c
                . . . . f 7 7 7 6 f 6 6 f 6 7 f
                . . . . f 7 7 7 7 7 7 7 7 7 7 f
                . . . . f 6 7 7 c 6 7 7 7 7 f .
                . . c c c f 6 7 7 c c c c f . .
                . c 7 7 7 c c f 7 7 7 2 6 c . .
                c 7 7 7 7 6 f c 7 7 2 7 7 6 c .
                c c c 6 6 6 c 6 6 7 1 1 1 1 c .
                . . c 6 6 6 6 6 6 1 1 1 1 1 c .
                . . c 6 6 6 6 6 1 1 1 1 1 6 c .
                . . c c 6 6 7 1 1 1 1 1 6 c . .
                . . . c c c c c c c c c c . . .
                """)],
        100,
        True)
controller.right.on_event(ControllerButtonEvent.REPEATED, on_right_repeated)

def on_on_overlap4(sprite4, otherSprite4):
    info.change_life_by(-1)
    tiles.place_on_random_tile(F2, sprites.castle.tile_grass3)
    tiles.place_on_random_tile(S2, sprites.castle.tile_grass3)
sprites.on_overlap(SpriteKind.player, SpriteKind.S, on_on_overlap4)

Schatz2: Sprite = None
Y: Sprite = None
S2: Sprite = None
F2: Sprite = None
Herbert: Sprite = None
tiles.set_current_tilemap(tilemap("""
    Level1
    """))
Herbert = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . . f f f f . . . . . .
        . . . . f f f 2 2 f f f . . . .
        . . . f f f 2 2 2 2 f f f . . .
        . . f f f e e e e e e f f f . .
        . . f e e 2 2 2 2 2 2 e f f . .
        . f f e 2 f f f f f f 2 e f f .
        . f f f f f e e e e f f f f f .
        . . f e f b f 4 4 f b f e f . .
        . . f e 4 1 f d d f 1 4 e f . .
        . . e f f f f d d d 4 e f . . .
        . . f d d d d f 2 2 2 f e f . .
        . . f b b b b f 2 2 2 f 4 e . .
        . . f b b b b f 5 4 4 f . . . .
        . . . f c c f f f f f f . . . .
        . . . . f f . . . f f f . . . .
        """),
    SpriteKind.player)
controller.move_sprite(Herbert)
scene.camera_follow_sprite(Herbert)
F2 = sprites.create(img("""
        . f f f . . . . . . . . f f f .
        f f c . . . . . . . f c b b c .
        f c c . . . . . . f c b b c . .
        c f . . . . . . . f b c c c . .
        c f f . . . . . f f b b c c . .
        f f f c c . c c f b c b b c . .
        f f f c c c c c f b c c b c . .
        . f c 3 c c 3 b c b c c c . . .
        . c b 3 b c 3 b b c c c c . . .
        c c b b b b b b b b c c . . . .
        c b 1 b b b 1 b b b b f c . . .
        f b b b b b b b b b b f c c . .
        f b c b b b c b b b b f . . . .
        . f 1 f f f 1 b b b c f . . . .
        . . f b b b b b b c f . . . . .
        . . . f f f f f f f . . . . . .
        """),
    SpriteKind.F)
tiles.place_on_random_tile(F2, sprites.castle.tile_grass3)
S2 = sprites.create(img("""
        . . . . c c c c c c . . . . . .
        . . . c 6 7 7 7 7 6 c . . . . .
        . . c 7 7 7 7 7 7 7 7 c . . . .
        . c 6 7 7 7 7 7 7 7 7 6 c . . .
        . c 7 c 6 6 6 6 c 7 7 7 c . . .
        . f 7 6 f 6 6 f 6 7 7 7 f . . .
        . f 7 7 7 7 7 7 7 7 7 7 f . . .
        . . f 7 7 7 7 6 c 7 7 6 f c . .
        . . . f c c c c 7 7 6 f 7 7 c .
        . . c 7 2 7 7 7 6 c f 7 7 7 7 c
        . c 7 7 2 7 7 c f c 6 7 7 6 c c
        c 1 1 1 1 7 6 f c c 6 6 6 c . .
        f 1 1 1 1 1 6 6 c 6 6 6 6 f . .
        f 6 1 1 1 1 1 6 6 6 6 6 c f . .
        . f 6 1 1 1 1 1 1 6 6 6 f . . .
        . . c c c c c c c c c f . . . .
        """),
    SpriteKind.S)
S2.follow(Herbert, 45)
tiles.place_on_random_tile(S2, sprites.castle.tile_grass3)
tiles.place_on_random_tile(Herbert, sprites.castle.tile_dark_grass2)
F2.follow(Herbert, 35)
info.set_life(3)
Y = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . 5 5 . . . . .
        . . . . . . . . 5 . . 5 . . . .
        . . . 5 5 5 5 5 5 . . 2 5 . . .
        . . . 5 . 5 . . 5 . . 5 . . . .
        . . . . . . . . . 5 5 . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        """),
    SpriteKind.food)
tiles.place_on_random_tile(Y, sprites.skillmap.island_tile4)

def on_forever():
    tiles.set_wall_at(tiles.get_tile_location(1, 0), True)
    tiles.set_wall_at(tiles.get_tile_location(5, 0), True)
    tiles.set_wall_at(tiles.get_tile_location(6, 0), True)
    tiles.set_wall_at(tiles.get_tile_location(7, 0), True)
    tiles.set_wall_at(tiles.get_tile_location(10, 0), True)
    tiles.set_wall_at(tiles.get_tile_location(11, 0), True)
    tiles.set_wall_at(tiles.get_tile_location(15, 0), True)
    tiles.set_wall_at(tiles.get_tile_location(0, 1), True)
    tiles.set_wall_at(tiles.get_tile_location(2, 1), True)
    tiles.set_wall_at(tiles.get_tile_location(6, 1), True)
    tiles.set_wall_at(tiles.get_tile_location(2, 2), True)
    tiles.set_wall_at(tiles.get_tile_location(13, 2), True)
    tiles.set_wall_at(tiles.get_tile_location(12, 3), True)
    tiles.set_wall_at(tiles.get_tile_location(13, 3), True)
    tiles.set_wall_at(tiles.get_tile_location(14, 3), True)
    tiles.set_wall_at(tiles.get_tile_location(6, 4), True)
    tiles.set_wall_at(tiles.get_tile_location(7, 4), True)
    tiles.set_wall_at(tiles.get_tile_location(13, 4), True)
    tiles.set_wall_at(tiles.get_tile_location(14, 4), True)
    tiles.set_wall_at(tiles.get_tile_location(1, 5), True)
    tiles.set_wall_at(tiles.get_tile_location(4, 5), True)
    tiles.set_wall_at(tiles.get_tile_location(1, 6), True)
    tiles.set_wall_at(tiles.get_tile_location(10, 6), True)
    tiles.set_wall_at(tiles.get_tile_location(13, 6), True)
    tiles.set_wall_at(tiles.get_tile_location(2, 7), True)
    tiles.set_wall_at(tiles.get_tile_location(8, 7), True)
    tiles.set_wall_at(tiles.get_tile_location(3, 8), True)
    tiles.set_wall_at(tiles.get_tile_location(4, 8), True)
    tiles.set_wall_at(tiles.get_tile_location(7, 8), True)
    tiles.set_wall_at(tiles.get_tile_location(8, 8), True)
    tiles.set_wall_at(tiles.get_tile_location(12, 8), True)
    tiles.set_wall_at(tiles.get_tile_location(15, 8), True)
    tiles.set_wall_at(tiles.get_tile_location(9, 9), True)
    tiles.set_wall_at(tiles.get_tile_location(15, 9), True)
    tiles.set_wall_at(tiles.get_tile_location(2, 10), True)
    tiles.set_wall_at(tiles.get_tile_location(3, 10), True)
    tiles.set_wall_at(tiles.get_tile_location(8, 10), True)
    tiles.set_wall_at(tiles.get_tile_location(9, 10), True)
    tiles.set_wall_at(tiles.get_tile_location(12, 10), True)
    tiles.set_wall_at(tiles.get_tile_location(13, 11), True)
    tiles.set_wall_at(tiles.get_tile_location(0, 12), True)
    tiles.set_wall_at(tiles.get_tile_location(4, 12), True)
    tiles.set_wall_at(tiles.get_tile_location(10, 12), True)
    tiles.set_wall_at(tiles.get_tile_location(0, 13), True)
    tiles.set_wall_at(tiles.get_tile_location(4, 13), True)
    tiles.set_wall_at(tiles.get_tile_location(5, 13), True)
    tiles.set_wall_at(tiles.get_tile_location(10, 13), True)
    tiles.set_wall_at(tiles.get_tile_location(0, 14), True)
    tiles.set_wall_at(tiles.get_tile_location(5, 14), True)
    tiles.set_wall_at(tiles.get_tile_location(8, 14), True)
    tiles.set_wall_at(tiles.get_tile_location(10, 14), True)
    tiles.set_wall_at(tiles.get_tile_location(12, 14), True)
    tiles.set_wall_at(tiles.get_tile_location(0, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(1, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(4, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(5, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(6, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(7, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(11, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(12, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(13, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(14, 15), True)
    tiles.set_wall_at(tiles.get_tile_location(15, 15), True)
forever(on_forever)
