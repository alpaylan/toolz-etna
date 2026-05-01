"""Property functions for the toolz ETNA workload.

Each property is pure, total, deterministic, and returns ``PropertyResult``.
PascalCase property names in the manifest map to ``property_<snake>`` here.
"""
from __future__ import annotations

from collections.abc import Mapping
from operator import add
from typing import List, Tuple

from toolz import accumulate, dissoc, isdistinct, merge_with, partition_all, topk
from toolz.itertoolz import join
from toolz.sandbox.parallel import fold

from ._result import DISCARD, PASS, PropertyResult, fail


# ---------------------------------------------------------------------------
# 1. PartitionAllValidatesLength (partition_all_invalid_length_5a7e078_1)
# ---------------------------------------------------------------------------
class _ListWithBadLength(list):
    """List subclass whose ``__len__`` reports an off-by amount."""

    def __init__(self, contents, off_by):
        self._off_by = off_by
        super().__init__(contents)

    def __len__(self):  # type: ignore[override]
        return super().__len__() + self._off_by


def property_partition_all_validates_length(args: Tuple[int, int, int]) -> PropertyResult:
    """When a sequence's ``__len__`` lies, ``partition_all`` must EITHER
    raise ``LookupError`` (signalling the inconsistency) OR return the
    same tuples as honest iteration. Silently emitting ``no_pad``
    sentinels or dropping values is the bug.
    """
    base_len, n, off_by = args
    if not (1 <= base_len <= 12):
        return DISCARD
    if not (2 <= n <= 8):
        return DISCARD
    if off_by not in (-1, 1):
        return DISCARD
    if base_len + off_by < 0:
        return DISCARD
    real = list(range(base_len))
    expected = list(partition_all(n, iter(real)))  # honest iteration
    seq = _ListWithBadLength(real, off_by)
    try:
        actual = list(partition_all(n, seq))
    except LookupError:
        return PASS
    except Exception as e:
        return fail(
            f"partition_all({n!r}, ListWithBadLength(len={base_len}, "
            f"off_by={off_by})) raised {type(e).__name__} "
            f"(expected LookupError or honest output): {e}"
        )
    if actual == expected:
        return PASS
    return fail(
        f"partition_all({n!r}, ListWithBadLength(len={base_len}, "
        f"off_by={off_by})) = {actual!r}; expected LookupError or {expected!r}"
    )


# ---------------------------------------------------------------------------
# 2. JoinRightDefaultIterates (join_iteritems_namerror_80ae197_1)
# ---------------------------------------------------------------------------
def property_join_right_default_iterates(args: Tuple[List[int], List[int]]) -> PropertyResult:
    """A right-default join must iterate the unmatched left keys without
    raising ``NameError`` (or any other unexpected exception)."""
    left, right = args
    if not left:
        return DISCARD
    try:
        out = list(
            join(
                lambda x: x,
                left,
                lambda x: x,
                right,
                left_default=-1,
                right_default=-2,
            )
        )
    except NameError as e:
        return fail(f"join(...) raised NameError: {e}")
    except Exception as e:
        return fail(f"join(...) raised {type(e).__name__}: {e}")
    unmatched = set(left) - set(right)
    if unmatched:
        seen_unmatched = {pair[0] for pair in out if pair[1] == -2}
        if not (unmatched & seen_unmatched):
            return fail(
                f"join(...) did not yield right_default pairs for unmatched "
                f"left keys {sorted(unmatched)}; got {out!r}"
            )
    return PASS


# ---------------------------------------------------------------------------
# 3. FoldChunksizeOneRejected (fold_chunksize_one_e9c2724_1)
# ---------------------------------------------------------------------------
def property_fold_chunksize_one_rejected(args: int) -> PropertyResult:
    """``fold(binop, seq, chunksize=k)`` must raise ``AssertionError`` when
    ``k <= 1`` so callers cannot silently get a wrong reduction."""
    k = args
    if k > 1:
        return DISCARD
    seq = [1, 2, 3, 4]
    try:
        fold(add, seq, chunksize=k)
    except AssertionError:
        return PASS
    except Exception as e:
        return fail(
            f"fold(add, {seq!r}, chunksize={k!r}) raised "
            f"{type(e).__name__} instead of AssertionError: {e}"
        )
    return fail(
        f"fold(add, {seq!r}, chunksize={k!r}) returned silently; expected "
        f"AssertionError"
    )


# ---------------------------------------------------------------------------
# 4. TopkZeroKeyAccepted (topk_zero_key_falsy_dd87e4f_1)
# ---------------------------------------------------------------------------
def property_topk_zero_key_accepted(args: int) -> PropertyResult:
    """``topk(k, seq, key=0)`` must rank tuples by their zeroth element
    without raising — the integer 0 is a valid index key."""
    k = args
    if not (1 <= k <= 5):
        return DISCARD
    data = [(0, 4), (1, 3), (2, 2), (3, 1), (4, 0)]
    try:
        out = topk(k, data, 0)
    except Exception as e:
        return fail(
            f"topk({k!r}, {data!r}, 0) raised {type(e).__name__}: {e}"
        )
    expected = tuple(sorted(data, key=lambda t: t[0], reverse=True)[:k])
    if out != expected:
        return fail(f"topk({k!r}, {data!r}, 0) = {out!r}; expected {expected!r}")
    return PASS


# ---------------------------------------------------------------------------
# 5. DissocMissingKeyOk (dissoc_missing_key_keyerror_46b1726_1)
# ---------------------------------------------------------------------------
def property_dissoc_missing_key_ok(args: Tuple[List[int], int]) -> PropertyResult:
    """``dissoc`` is idempotent: dropping an absent key is a no-op, never
    a ``KeyError``."""
    keys, missing = args
    keys = list(dict.fromkeys(keys))
    if len(keys) < 4:
        return DISCARD
    if missing in keys:
        return DISCARD
    d = {k: k * 10 for k in keys}
    try:
        out = dissoc(d, missing)
    except KeyError as e:
        return fail(f"dissoc({d!r}, {missing!r}) raised KeyError: {e}")
    except Exception as e:
        return fail(f"dissoc({d!r}, {missing!r}) raised {type(e).__name__}: {e}")
    if out != d:
        return fail(f"dissoc({d!r}, {missing!r}) = {out!r}; expected {d!r}")
    return PASS


# ---------------------------------------------------------------------------
# 6. IsdistinctOnIterators (isdistinct_iter_broken_060cc4b_1)
# ---------------------------------------------------------------------------
def property_isdistinct_on_iterators(args: List[int]) -> PropertyResult:
    """``isdistinct(iter(xs))`` must equal ``isdistinct(xs)`` — the iterator
    form must work."""
    xs = args
    expected = len(set(xs)) == len(xs)
    try:
        actual = isdistinct(iter(xs))
    except Exception as e:
        return fail(
            f"isdistinct(iter({xs!r})) raised {type(e).__name__}: {e}"
        )
    if actual is not expected:
        return fail(
            f"isdistinct(iter({xs!r})) = {actual!r}; expected {expected!r}"
        )
    return PASS


# ---------------------------------------------------------------------------
# 7. AccumulateOnIterators (accumulate_iter_double_consume_1d78a46_1)
# ---------------------------------------------------------------------------
def property_accumulate_on_iterators(args: List[int]) -> PropertyResult:
    """``list(accumulate(add, iter(xs)))`` must equal
    ``list(accumulate(add, xs))`` — the iterator form must not skip
    element 1 by double-advancing the underlying iterator."""
    xs = args
    if not xs:
        return DISCARD
    try:
        from_list = list(accumulate(add, list(xs)))
        from_iter = list(accumulate(add, iter(xs)))
    except Exception as e:
        return fail(f"accumulate raised {type(e).__name__}: {e}")
    if from_list != from_iter:
        return fail(
            f"accumulate(add, iter({xs!r})) = {from_iter!r}; "
            f"accumulate(add, list({xs!r})) = {from_list!r}"
        )
    return PASS


# ---------------------------------------------------------------------------
# 8. MergeWithCustomMapping (merge_with_mapping_typecheck_c696ac6_1)
# ---------------------------------------------------------------------------
class _CustomMapping(Mapping):
    """Minimal non-dict Mapping for the merge_with test."""

    def __init__(self, payload: dict):
        self._d = dict(payload)

    def __getitem__(self, k):  # type: ignore[override]
        return self._d[k]

    def __iter__(self):  # type: ignore[override]
        return iter(self._d)

    def __len__(self) -> int:  # type: ignore[override]
        return len(self._d)


def property_merge_with_custom_mapping(args: List[Tuple[int, int]]) -> PropertyResult:
    """``merge_with(sum, m)`` for a custom non-dict ``Mapping`` ``m`` must
    return ``{k: sum([v])}`` — i.e. the same as ``merge_with(sum, dict(m))``."""
    pairs = args
    if not pairs:
        return DISCARD
    payload = dict(pairs)
    if not payload:
        return DISCARD
    m = _CustomMapping(payload)
    try:
        out = merge_with(sum, m)
    except Exception as e:
        return fail(
            f"merge_with(sum, _CustomMapping({payload!r})) raised "
            f"{type(e).__name__}: {e}"
        )
    expected = merge_with(sum, dict(payload))
    if out != expected:
        return fail(
            f"merge_with(sum, _CustomMapping({payload!r})) = {out!r}; "
            f"expected {expected!r}"
        )
    return PASS
