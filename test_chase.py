import numpy as np

from chase import fade_per_chase, find_chases, score, simulate_player


def test_finds_every_chase():
    v = simulate_player(9.0, 1.1, 0.0, np.random.default_rng(1), chases=6)
    assert len(find_chases(v, 9.0)) == 6


def test_walking_is_not_a_chase():
    assert find_chases(np.full(600, 1.3), 9.0) == []


def test_fade_is_seen():
    rng = np.random.default_rng(2)
    tired = score(simulate_player(9.0, 1.1, 0.03, rng), 9.0)
    fresh = score(simulate_player(9.0, 1.1, 0.0, rng), 9.0)
    assert fade_per_chase(tired) > 1.5 > fade_per_chase(fresh)
