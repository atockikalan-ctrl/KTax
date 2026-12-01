# KTax PULSE syntax — initial notes

KTax programs are plain-text files ending in `.ktax`. Commands are case-insensitive in the current preview; anchor names remain case-sensitive.

## Output

```ktax
TRANSMIT "Hello from KTax"
```

## Anchors

```ktax
ANCHOR FIXED language = "KTax"
ANCHOR ACTIVE score = 10
SHIFT score TO 20
INCREASE score BY 5
DECREASE score BY 2
```

An anchor is fixed unless declared active? In the current preview, unqualified anchors default to ACTIVE. Prefer explicitly writing FIXED or ACTIVE.

## Groups

```ktax
ANCHOR GROUP player
    FIXED name = "Creator"
    ACTIVE health = 100
END GROUP

TRANSMIT player.name
SHIFT player.health TO 80
```

Group members default to ACTIVE unless marked FIXED.

## Collections and expressions

Arrays store ordered values. Group values store named members.

```ktax
ANCHOR ACTIVE scores = [18, 42, 27]
ANCHOR ACTIVE player = {name: "Nova", level: 4}

APPEND scores WITH 35
INSERT scores AT 1 VALUE 22
REMOVE scores AT 0
SORT scores
REVERSE scores

TRANSMIT scores[0]
TRANSMIT player.name
SHIFT player.level TO player.level + 1
TRANSMIT LENGTH(scores)
```

Array indexes start at zero. Arrays can be read with `items[index]`; group members can be read with `player.name`. Arrays are mutable values, so collection commands update the existing array.

Available collection commands:

- `APPEND array WITH value`
- `INSERT array AT index VALUE value`
- `REMOVE array AT index`
- `SORT array` (numbers sort numerically; other values sort by their text form)
- `REVERSE array`

Built-in expression functions include `LENGTH`, `NUMBER`, `TEXT`, `ROUND`, `FLOOR`, `CEILING`, `ABS`, `MIN`, `MAX`, `RANDOM`, `TYPE`, and `CONTAINS`. For example, `RANDOM(1, 10)` returns a random number in the range from 1 up to (but not including) 10.

## Conditions and repetition

```ktax
TRIGGER score >= 10
    TRANSMIT "High score"
OTHERWISE
    TRANSMIT "Keep trying"
END TRIGGER

REPEAT 3 TIMES
    TRANSMIT "Pulse"
END REPEAT

CYCLE pulse FROM 1 TO 4
    TRANSMIT pulse
END CYCLE
```

`CYCLE` walks through an inclusive range of whole numbers. It can count upward or downward, with a maximum range of 1,000 steps.

## Input

```ktax
LISTEN playerName "What is your name?"
TRANSMIT "Welcome, " + playerName
```

`LISTEN` asks for text using the browser's input prompt and stores the answer in a new anchor.

## Channels, parameters and return values

Channels are reusable routines. They can accept arguments, use local parameters, and return a value with `REPLY`. A channel can be called with `INVOKE` or used directly inside an expression.

```ktax
CHANNEL clamp(value, minimum, maximum)
    TRIGGER value < minimum
        REPLY minimum
    OTHERWISE
        TRIGGER value > maximum
            REPLY maximum
        OTHERWISE
            REPLY value
        END TRIGGER
    END TRIGGER
END CHANNEL

ANCHOR ACTIVE health = clamp(125, 0, 100)
TRANSMIT health
INVOKE clamp(50, 0, 100)
```

Channel parameters are local to each call. A channel without `REPLY` returns NULL.

## Iteration

```ktax
ANCHOR ACTIVE values = [4, 8, 12]
ANCHOR ACTIVE index = 0

WHILE index < LENGTH(values)
    TRANSMIT values[index]
    INCREASE index BY 1
END WHILE

EACH value IN values
    TRANSMIT value
END EACH
```

`WHILE` repeats while its condition is true and stops with an error after 1,000 iterations to protect the browser. `EACH` visits every item in an array or every character in text.

## Drawing

```ktax
CANVAS scene SIZE 640, 360

DRAW RECTANGLE
    POSITION 40, 50
    SIZE 120, 80
    COLOR "#67e8f9"
END DRAW

DRAW CIRCLE
    POSITION 260, 130
    SIZE 45
    COLOR "#a78bfa"
END DRAW
```


## 2D platformer games

The browser engine now has an early built-in platformer runtime. A game runs in the Creation Stage and responds to keyboard input.

```ktax
GAME "Pulse Jumper" SIZE 800, 450
WORLD GRAVITY 0.65
WORLD BACKGROUND "#111a27"

PLAYER hero POSITION 55, 330 SIZE 30, 40 COLOR "#65d9e8"

PLATFORM POSITION 0, 410 SIZE 800, 40 COLOR "#53677f"
PLATFORM POSITION 190, 335 SIZE 145, 18 COLOR "#53677f"
PLATFORM POSITION 390, 270 SIZE 145, 18 COLOR "#53677f"

GOAL POSITION 690, 155 SIZE 24, 50 COLOR "#8ee0ad"

CONTROL hero LEFT "A" RIGHT "D" JUMP "SPACE" SPEED 4 JUMP POWER 13
START GAME
```

Supported game commands:

- `GAME "name" SIZE width, height` creates a game stage.
- `WORLD GRAVITY number` sets downward acceleration.
- `WORLD BACKGROUND "color"` sets the stage background.
- `PLAYER name POSITION x, y SIZE width, height COLOR "color"` creates the player.
- `PLATFORM POSITION x, y SIZE width, height COLOR "color"` creates solid platforms.
- `GOAL POSITION x, y SIZE width, height COLOR "color"` creates the finish marker.
- `CONTROL name LEFT "A" RIGHT "D" JUMP "SPACE" SPEED 4 JUMP POWER 13` assigns controls and movement.
- `START GAME` starts the real-time game loop.

The first runtime includes left/right movement, jumping, gravity, platform collision, falling respawn, and finish detection. This is an early platformer foundation, not yet a full game engine: sprites, animation commands, sound, enemies, scrolling cameras, and custom per-frame game logic are still future work.

## Current limitations

The front-page editor is the general-purpose PULSE workspace. It supports output, anchors and groups, expressions, conditions, repetition, cycles, channels, browser text input, 2D drawing, and the early platformer runtime. The 2D stage is optional; ordinary programs do not need to create a game. The engine is still an early version: general-purpose keyboard/mouse event handlers, sprite loading, animation timelines, sound, persistent project storage, and a complete standard library are future work. A separate 3D scripting mode is a possible next stage, not part of this release.


## Advanced 2D platformer features

The platformer runtime supports multiple named levels, a directional dash, hazards and checkpoints.

```ktax
GAME "Pulse Rift" SIZE 800, 450
WORLD GRAVITY 0.68
PLAYER runner POSITION 40, 360 SIZE 30, 40 COLOR "#67e8f9"
CONTROL runner LEFT "A" RIGHT "D" JUMP "SPACE" SPEED 4.5 JUMP POWER 13
DASH runner KEY "TAB" SPEED 14 DURATION 9 COOLDOWN 38

LEVEL "First Pulse"
    PLATFORM POSITION 0, 410 SIZE 235, 40
    PLATFORM POSITION 315, 410 SIZE 235, 40
    HAZARD POSITION 145, 385 SIZE 48, 25
    CHECKPOINT POSITION 485, 360 SIZE 12, 50
    GOAL POSITION 750, 355 SIZE 24, 55
END LEVEL

LEVEL "Second Pulse"
    PLATFORM POSITION 0, 410 SIZE 175, 40
    PLATFORM POSITION 260, 355 SIZE 145, 18
    PLATFORM POSITION 485, 300 SIZE 135, 18
    GOAL POSITION 750, 300 SIZE 24, 55
END LEVEL

START GAME
```

- `DASH player KEY "TAB" SPEED 14 DURATION 9 COOLDOWN 38` gives the player a short horizontal burst in the direction they last faced. Duration and cooldown are measured in game frames.
- `LEVEL "name"` starts a level definition; close it with `END LEVEL`. Each level needs at least one platform and one goal.
- `HAZARD POSITION x, y SIZE width, height` adds a damaging obstacle. Touching it returns the player to the latest checkpoint.
- `CHECKPOINT POSITION x, y SIZE width, height` sets the respawn point when touched.
- Reaching a level's goal loads the next level. Reaching the final goal completes the game.

The current runtime is an early platformer foundation. It has keyboard movement, jumping, gravity, basic platform collision, dash, hazards, checkpoints and sequential level transitions. It does not yet have sprite animation, moving platforms, enemies, sound, save files or a level editor.
