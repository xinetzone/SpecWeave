"""切分口径：训练与评估共用的唯一实现。"""

import pytest

from qc_cascade.split import split_indices


def test_split_is_disjoint_and_complete():
    train, val = split_indices(10, 0.3, seed=3)
    assert len(val) == 3
    assert len(train) == 7
    assert set(train).isdisjoint(val)
    assert sorted(train + val) == list(range(10))


def test_split_single_sample_has_no_validation():
    train, val = split_indices(1, 0.5, seed=0)
    assert train == [0]
    assert val == []


def test_split_rejects_invalid_ratio():
    with pytest.raises(ValueError):
        split_indices(5, 1.0)
    with pytest.raises(ValueError):
        split_indices(0, 0.2)
