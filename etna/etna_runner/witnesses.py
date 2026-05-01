"""Concrete witnesses for the toolz ETNA workload.

Each ``witness_<snake>_case_<tag>`` is a no-arg function calling
``property_<snake>`` with frozen inputs. On the base tree every witness
returns PASS; with the corresponding patch reverse-applied, the witness
returns ``fail(...)``.
"""
from __future__ import annotations

from . import properties
from ._result import PropertyResult


def witness_partition_all_validates_length_case_off_by_one() -> PropertyResult:
    # base_len=2, n=5, off_by=+1 → ListWithBadLength reports len=3 but iterates
    # 2 items. fast path: end = 3 % 5 = 3, prev = (1, no_pad, no_pad, no_pad,
    # no_pad). prev[end-1]=prev[2]=no_pad → bug yields prev[:3] which contains
    # no_pad sentinels; fix raises LookupError.
    return properties.property_partition_all_validates_length((2, 5, 1))


def witness_join_right_default_iterates_case_basic() -> PropertyResult:
    # Left has key 0, 1; right has key 1 only. Right-default branch must
    # iterate unmatched keys (0) and yield (0, -2). Bug NameErrors.
    return properties.property_join_right_default_iterates(([0, 1], [1]))


def witness_fold_chunksize_one_rejected_case_basic() -> PropertyResult:
    return properties.property_fold_chunksize_one_rejected(1)


def witness_topk_zero_key_accepted_case_basic() -> PropertyResult:
    return properties.property_topk_zero_key_accepted(2)


def witness_dissoc_missing_key_ok_case_basic() -> PropertyResult:
    # 5 base keys, drop one missing key. fast path triggers (1 < .6*5=3).
    return properties.property_dissoc_missing_key_ok(([1, 2, 3, 4, 5], 99))


def witness_isdistinct_on_iterators_case_basic() -> PropertyResult:
    return properties.property_isdistinct_on_iterators([1, 2, 3])


def witness_accumulate_on_iterators_case_basic() -> PropertyResult:
    return properties.property_accumulate_on_iterators([1, 2, 3])


def witness_merge_with_custom_mapping_case_basic() -> PropertyResult:
    return properties.property_merge_with_custom_mapping([(1, 10), (2, 20)])
