from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS `items` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `name` VARCHAR(100) NOT NULL,
    `price` DOUBLE NOT NULL
) CHARACTER SET utf8mb4;
CREATE TABLE IF NOT EXISTS `aerich` (
    `id` INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
    `version` VARCHAR(255) NOT NULL,
    `app` VARCHAR(100) NOT NULL,
    `content` JSON NOT NULL
) CHARACTER SET utf8mb4;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "eJztlWFr2zAQhv9K8KcOutF66Vr2zclSlpElI11LoRSj2LIjIkuuJW8NJf+9d7IdOU5iWt"
    "hYA/sU+733pLsn8unJSWRIufow1DRxPneeHEESCg8b+nHHIWlqVRQ0mXFjZOAwCpkpnZFA"
    "gxgRrihIIVVBxlLNpABV5JyjKAMwMhFbKRfsIae+ljHVc5pB4O4eZCZC+khV9Zou/IhRHm"
    "7UyULc2+i+XqZGGwp9aYy428wPJM8TYc3pUs+lWLuZ0KjGVNCMaIrL6yzH8rG6ss2qo6JS"
    "aylKrOWENCI517V2X8ggkAL5QTXKNBjjLu/d0+559+Ljp+4FWEwla+V8VbRney8SDYHxT2"
    "dl4kSTwmEwWm7md4tcf06y3egqfwMelNyEV6Fqo1cJFp89Mn+IX0IefU5FrOfwenpy0kLr"
    "xpv2v3rTI3C9w24kHOPicI/LkFvEEKlFmGYs2MHwkkuy5/ytMxoUI0x5mxxbsH2ZXPdGg8"
    "6P6aA/vBpOxthAslQP3AZRAgFmBGrTgTcChvgtR4vaqURhRoLFb5KF/lZEunKfdzuUuElT"
    "IYLEBg02iO2Uo82j8G/Mdw29MtI69oj1/J97BzT3ftFMYUmvGH21lMOcfu7Z2QumH7j2Tj"
    "8T25x++Gm8AmJpP0yAf+X6gB01Lb7BTYjfribj3RBrKQ2Q1wIavAtZoI87nCl9/zaxtlDE"
    "rs0NosobpIJ39N27bXLtjyY9Q0EqHWdmFbNA719fL6tnMxCZgA=="
)
