def on_on_chat():
    mobs.spawn(CHICKEN, pos(0, 10, 0))
player.on_chat("run", on_on_chat)
