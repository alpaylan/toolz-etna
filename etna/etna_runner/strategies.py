"""Hypothesis SearchStrategy builders for the toolz ETNA workload.

CrossHair-compatible: ``st.integers``, ``st.lists``, ``st.tuples``,
``st.booleans`` only. No custom ``@composite`` that branches on intermediate
state.
"""
from __future__ import annotations

from hypothesis import strategies as st

_INT = st.integers(min_value=-100, max_value=100)
_SMALL_NAT = st.integers(min_value=0, max_value=10)


def strategy_partition_all_validates_length():
    return st.tuples(
        st.integers(min_value=1, max_value=12),  # base_len
        st.integers(min_value=2, max_value=8),   # n
        st.sampled_from([-1, 1]),                # off_by
    )


def strategy_join_right_default_iterates():
    return st.tuples(
        st.lists(_SMALL_NAT, min_size=1, max_size=4),  # left keys
        st.lists(_SMALL_NAT, max_size=4),              # right keys
    )


def strategy_fold_chunksize_one_rejected():
    return st.integers(min_value=-3, max_value=1)


def strategy_topk_zero_key_accepted():
    return st.integers(min_value=1, max_value=5)


def strategy_dissoc_missing_key_ok():
    return st.tuples(
        st.lists(st.integers(min_value=0, max_value=20),
                 min_size=4, max_size=8, unique=True),
        st.integers(min_value=100, max_value=200),  # missing key
    )


def strategy_isdistinct_on_iterators():
    return st.lists(_INT, max_size=8)


def strategy_accumulate_on_iterators():
    return st.lists(_INT, min_size=1, max_size=8)


def strategy_merge_with_custom_mapping():
    return st.lists(
        st.tuples(_SMALL_NAT, _INT),
        min_size=1, max_size=4, unique_by=lambda kv: kv[0],
    )
