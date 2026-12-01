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
```

## Channels

```ktax
CHANNEL greet
    TRANSMIT "Welcome"
END CHANNEL

INVOKE greet
```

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

## Current limitations

The first browser preview is intentionally small. It does not yet include parameterized channels, interactive keyboard/mouse events, sprite loading, animation timelines, sound, persistent project storage, or a complete standard library. These are planned language/runtime features, not supported syntax yet.
