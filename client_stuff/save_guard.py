import hashlib

ADDR_SAVE_MARKER = 0x1F9C58  # 4 octets
ADDR_SAVE_HASH = 0x1F9C5C    # 8 octets
SAVE_MARKER = b"RAP1"
SAVE_HASH_SIZE = 8


def compute_save_hash(seed_name: str, team: int, slot: int) -> bytes:
    """Empreinte de 8 octets qui identifie un slot d'une partie multiworld."""
    key = f"{seed_name}|{team}|{slot}".encode()
    return hashlib.blake2b(key, digest_size=SAVE_HASH_SIZE).digest()


def is_expected_save(seed_name: str, team: int, slot: int, save_value: bytes | bytearray) -> bool:
    save_marker = save_value[0:4]
    save_hash = save_value[4:4 + SAVE_HASH_SIZE]
    return (save_marker == SAVE_MARKER and
    save_hash == compute_save_hash(seed_name, team, slot))
