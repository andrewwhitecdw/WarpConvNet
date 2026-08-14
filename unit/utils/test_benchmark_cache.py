# SPDX-FileCopyrightText: Copyright (c) 2025 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0

from warpconvnet.utils.benchmark_cache import _int_sequence_hash


def _expected_hash(values):
    x = 0
    for v in values:
        x = (x * 31 + hash(v)) & 0xFFFFFFFF
    return x


def test_int_sequence_hash_empty():
    assert _int_sequence_hash([]) == 0
    assert _int_sequence_hash(()) == 0


def test_int_sequence_hash_nonempty():
    for seq in ([1, 2, 3], (4, 5, 6, 7), [0xFFFFFFFF, 1]):
        assert _int_sequence_hash(seq) == _expected_hash(seq)


def test_int_sequence_hash_deterministic():
    assert _int_sequence_hash([1, 2, 3]) == _int_sequence_hash([1, 2, 3])
