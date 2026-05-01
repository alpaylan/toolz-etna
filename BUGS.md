# toolz — Injected Bugs

Pure-Python functional utilities — bug fixes mined from upstream history.

Total mutations: 8

## Bug Index

| # | Variant | Name | Location | Injection | Fix Commit |
|---|---------|------|----------|-----------|------------|
| 1 | `accumulate_iter_double_consume_1d78a46_1` | `accumulate_iter_double_consume` | `toolz/itertoolz.py:57` | `patch` | `1d78a46bffd43c9a232715303fdfc61ef9a1b424` |
| 2 | `dissoc_missing_key_keyerror_46b1726_1` | `dissoc_missing_key_keyerror` | `toolz/dicttoolz.py:220` | `patch` | `46b17268bbd3c960f5471ea4dc9d68af976fc0cd` |
| 3 | `fold_chunksize_one_e9c2724_1` | `fold_chunksize_one` | `toolz/sandbox/parallel.py:53` | `patch` | `e9c2724108a1487a1e781c86999ccd9d73471653` |
| 4 | `isdistinct_iter_broken_060cc4b_1` | `isdistinct_iter_broken` | `toolz/itertoolz.py:287` | `patch` | `060cc4bf8627c35e733c8037d9a4eebd0edb7fab` |
| 5 | `join_iteritems_namerror_80ae197_1` | `join_iteritems_namerror` | `toolz/itertoolz.py:918` | `patch` | `80ae19783d10852619d435253cfc2e052be7a73c` |
| 6 | `merge_with_mapping_typecheck_c696ac6_1` | `merge_with_mapping_typecheck` | `toolz/dicttoolz.py:57` | `patch` | `c696ac6f3c2962b370fe8dda78c64cf2564e1457` |
| 7 | `partition_all_invalid_length_5a7e078_1` | `partition_all_invalid_length` | `toolz/itertoolz.py:729` | `patch` | `5a7e078c941c990dcaca53ac6920e5d5c0b1475f` |
| 8 | `topk_zero_key_falsy_dd87e4f_1` | `topk_zero_key_falsy` | `toolz/itertoolz.py:990` | `patch` | `dd87e4f20f6ef591a57f3d28f43c1d1eb1318794` |

## Property Mapping

| Variant | Property | Witness(es) |
|---------|----------|-------------|
| `accumulate_iter_double_consume_1d78a46_1` | `AccumulateOnIterators` | `witness_accumulate_on_iterators_case_basic` |
| `dissoc_missing_key_keyerror_46b1726_1` | `DissocMissingKeyOk` | `witness_dissoc_missing_key_ok_case_basic` |
| `fold_chunksize_one_e9c2724_1` | `FoldChunksizeOneRejected` | `witness_fold_chunksize_one_rejected_case_basic` |
| `isdistinct_iter_broken_060cc4b_1` | `IsdistinctOnIterators` | `witness_isdistinct_on_iterators_case_basic` |
| `join_iteritems_namerror_80ae197_1` | `JoinRightDefaultIterates` | `witness_join_right_default_iterates_case_basic` |
| `merge_with_mapping_typecheck_c696ac6_1` | `MergeWithCustomMapping` | `witness_merge_with_custom_mapping_case_basic` |
| `partition_all_invalid_length_5a7e078_1` | `PartitionAllValidatesLength` | `witness_partition_all_validates_length_case_off_by_one` |
| `topk_zero_key_falsy_dd87e4f_1` | `TopkZeroKeyAccepted` | `witness_topk_zero_key_accepted_case_basic` |

## Framework Coverage

| Property | proptest | quickcheck | crabcheck | hegel |
|----------|---------:|-----------:|----------:|------:|
| `AccumulateOnIterators` | ✓ | ✓ | ✓ | ✓ |
| `DissocMissingKeyOk` | ✓ | ✓ | ✓ | ✓ |
| `FoldChunksizeOneRejected` | ✓ | ✓ | ✓ | ✓ |
| `IsdistinctOnIterators` | ✓ | ✓ | ✓ | ✓ |
| `JoinRightDefaultIterates` | ✓ | ✓ | ✓ | ✓ |
| `MergeWithCustomMapping` | ✓ | ✓ | ✓ | ✓ |
| `PartitionAllValidatesLength` | ✓ | ✓ | ✓ | ✓ |
| `TopkZeroKeyAccepted` | ✓ | ✓ | ✓ | ✓ |

## Bug Details

### 1. accumulate_iter_double_consume

- **Variant**: `accumulate_iter_double_consume_1d78a46_1`
- **Location**: `toolz/itertoolz.py:57` (inside `accumulate`)
- **Property**: `AccumulateOnIterators`
- **Witness(es)**:
  - `witness_accumulate_on_iterators_case_basic` — accumulate(add, iter([1,2,3])) — bug returns [1,4], fix returns [1,3,6]
- **Source**: internal — Fixed bug in the accumulate function
  > ``accumulate`` started with ``result = next(iter(seq))`` and then iterated the rest with ``itertools.islice(seq, 1, None)``. For a true iterator argument, ``next(iter(seq))`` and ``islice(seq, 1, None)`` operate on the same underlying iterator: ``next`` consumes element 0, then ``islice(seq, 1, None)`` skips one MORE — so element 1 is dropped and accumulation starts from element 2. The fix binds ``seq = iter(seq)`` once and iterates it directly, yielding the correct result for both list and iterator inputs.
- **Fix commit**: `1d78a46bffd43c9a232715303fdfc61ef9a1b424` — Fixed bug in the accumulate function
- **Invariant violated**: For any list ``xs`` and any binary operator ``binop``, ``list(accumulate(binop, iter(xs)))`` equals ``list(accumulate(binop, xs))``.
- **How the mutation triggers**: The mutation reverts ``seq = iter(seq)`` + ``for elem in seq`` to the buggy double-consume pattern (``next(iter(seq))`` + ``itertools.islice(seq, 1, None)``). On iterators, element 1 is silently skipped — ``list(accumulate(add, iter([1,2,3])))`` returns ``[1, 4]`` instead of ``[1, 3, 6]``.

### 2. dissoc_missing_key_keyerror

- **Variant**: `dissoc_missing_key_keyerror_46b1726_1`
- **Location**: `toolz/dicttoolz.py:220` (inside `dissoc`)
- **Property**: `DissocMissingKeyOk`
- **Witness(es)**:
  - `witness_dissoc_missing_key_ok_case_basic` — 5-key dict, drop one missing key (fast path) — bug raises KeyError, fix returns the dict
- **Source**: [#258](https://github.com/pytoolz/toolz/issues/258), internal — Make dissoc idempotent per #258.
  > ``dissoc(d, *keys)`` deleted each key unconditionally on the small-keys fast path (``len(keys) < len(d) * .6``). Calling ``dissoc({'x': 1}, 'y')`` raised ``KeyError`` even though dropping a missing key should be a no-op. The fix wraps the ``del`` in ``if key in d2``, matching the semantics of the slow set-difference path.
- **Fix commit**: `46b17268bbd3c960f5471ea4dc9d68af976fc0cd` — Make dissoc idempotent per #258.
- **Invariant violated**: ``dissoc(d, *keys)`` is idempotent and ignores missing keys: ``dissoc({'x': 1}, 'y')`` returns ``{'x': 1}`` and ``dissoc(dissoc({'x': 1}, 'x'), 'x')`` returns ``{}``.
- **How the mutation triggers**: The mutation drops the ``if key in d2`` guard on the fast path. With one key in ``d`` and one missing key supplied, the fast path is taken (1 < 1*.6 is False — actually fast path covers up to 60% — for a single-key dict where supplied key is missing, ``len(keys)=1 < .6`` is False, so it takes the SET branch). To reliably hit the fast path we need a larger ``d`` so 1 < .6*N is True; the witness uses a 5-element dict and a single missing key.

### 3. fold_chunksize_one

- **Variant**: `fold_chunksize_one_e9c2724_1`
- **Location**: `toolz/sandbox/parallel.py:53` (inside `fold`)
- **Property**: `FoldChunksizeOneRejected`
- **Witness(es)**:
  - `witness_fold_chunksize_one_rejected_case_basic` — fold(add, [1,2,3,4], chunksize=1) must raise; bug returns silently
- **Source**: internal — raise if chunksize less than two
  > ``toolz.sandbox.parallel.fold`` partitions the sequence into chunks of size ``chunksize`` and reduces each chunk before combining. With ``chunksize <= 1`` the per-chunk reduce never sees two elements, so it returns the single element instead of applying ``binop`` — and the overall result is wrong (e.g. ``fold(add, [1,2,3,4], chunksize=1)`` returns the last element rather than the sum). The fix asserts ``chunksize > 1`` so the misuse fails loudly.
- **Fix commit**: `e9c2724108a1487a1e781c86999ccd9d73471653` — raise if chunksize less than two
- **Invariant violated**: ``toolz.sandbox.parallel.fold(binop, seq, chunksize=k)`` raises ``AssertionError`` for any ``k <= 1``.
- **How the mutation triggers**: The mutation drops the ``assert chunksize > 1`` line. With ``chunksize=1`` the function silently produces a wrong reduction (the sequence is not actually combined), so the test that expects ``AssertionError`` instead observes a return value.

### 4. isdistinct_iter_broken

- **Variant**: `isdistinct_iter_broken_060cc4b_1`
- **Location**: `toolz/itertoolz.py:287` (inside `isdistinct`)
- **Property**: `IsdistinctOnIterators`
- **Witness(es)**:
  - `witness_isdistinct_on_iterators_case_basic` — isdistinct(iter([1,2,3])) — bug TypeErrors, fix returns True
- **Source**: [#89](https://github.com/pytoolz/toolz/issues/89), internal — `isdistinct` now works on iterators.  See #89
  > ``isdistinct(seq)`` was implemented as ``len(seq) == len(set(seq))``. For iterators (anything where ``iter(seq) is seq``) this is wrong on two counts: ``len`` raises ``TypeError`` for iterators with no ``__len__``, and even when it doesn't, ``set(seq)`` consumes the iterator so ``len(seq)`` is then computed against an empty iterator. The fix dispatches on whether the input is its own iterator, and walks it once.
- **Fix commit**: `060cc4bf8627c35e733c8037d9a4eebd0edb7fab` — `isdistinct` now works on iterators.  See #89
- **Invariant violated**: ``isdistinct(iter(xs))`` returns the same boolean as ``isdistinct(xs)`` for any sequence ``xs``.
- **How the mutation triggers**: The mutation collapses ``isdistinct`` back to ``return len(seq) == len(set(seq))``. Passing ``iter([1,2,3])`` raises ``TypeError`` (iterators have no ``__len__``); passing a generator likewise.

### 5. join_iteritems_namerror

- **Variant**: `join_iteritems_namerror_80ae197_1`
- **Location**: `toolz/itertoolz.py:918` (inside `join`)
- **Property**: `JoinRightDefaultIterates`
- **Witness(es)**:
  - `witness_join_right_default_iterates_case_basic` — Full outer join with one unmatched left key — bug NameErrors, fix yields the unmatched pair
- **Source**: internal — Fix missed items call.
  > The full / right-default branch of ``join`` iterated unmatched left keys with ``iteritems(d)``. ``iteritems`` is defined in ``toolz.compatibility`` but never imported into ``toolz.itertoolz``, so any ``join(..., right_default=...)`` call where some left keys went unmatched would raise ``NameError`` at iteration time. The fix uses ``d.items()`` directly.
- **Fix commit**: `80ae19783d10852619d435253cfc2e052be7a73c` — Fix missed items call.
- **Invariant violated**: ``join(leftkey, leftseq, rightkey, rightseq, right_default=...)`` yields one ``(left_match, right_default)`` tuple per left key with no matching right element — without raising.
- **How the mutation triggers**: The mutation reverts ``d.items()`` back to ``iteritems(d)``. Since ``iteritems`` is not imported in ``toolz/itertoolz.py``, the unmatched-keys loop raises NameError as soon as it is reached.

### 6. merge_with_mapping_typecheck

- **Variant**: `merge_with_mapping_typecheck_c696ac6_1`
- **Location**: `toolz/dicttoolz.py:57` (inside `merge_with`)
- **Property**: `MergeWithCustomMapping`
- **Witness(es)**:
  - `witness_merge_with_custom_mapping_case_basic` — Custom Mapping with one key — bug TypeErrors, fix returns {key: func([value])}
- **Source**: internal — Also fix merge_with
  > ``merge_with(func, *dicts)`` accepts either a list of dicts or a single iterable-of-dicts. To dispatch, it tested ``not isinstance(dicts[0], dict)`` — but a custom Mapping subclass that does NOT subclass ``dict`` would be wrongly treated as ``iterable-of-dicts`` and unpacked, raising ``TypeError`` (or producing nonsense). The fix tests against ``collections.abc.Mapping``, which is the correct ABC.
- **Fix commit**: `c696ac6f3c2962b370fe8dda78c64cf2564e1457` — Also fix merge_with
- **Invariant violated**: ``merge_with(func, m)`` where ``m`` is any ``Mapping`` (not necessarily a ``dict``) returns a result equal to ``merge_with(func, dict(m))``.
- **How the mutation triggers**: The mutation reverts the isinstance check from ``Mapping`` back to ``dict``. A custom ``Mapping`` subclass that does not inherit from ``dict`` is now treated as an iterable of dicts; ``merge_with`` then iterates the mapping (which yields keys, not dicts) and crashes.

### 7. partition_all_invalid_length

- **Variant**: `partition_all_invalid_length_5a7e078_1`
- **Location**: `toolz/itertoolz.py:729` (inside `partition_all`)
- **Property**: `PartitionAllValidatesLength`
- **Witness(es)**:
  - `witness_partition_all_validates_length_case_off_by_one` — List subclass whose __len__ over-reports by one — fix raises, bug emits sentinel
- **Source**: [#603](https://github.com/pytoolz/toolz/pull/603), [#602](https://github.com/pytoolz/toolz/issues/602), internal — Raise in partition_all when length is invalid (#603)
  > ``partition_all`` blindly trusts ``len(seq) % n`` to decide where the no-pad sentinels start in the final tuple. If the iterable's ``__len__`` lies (e.g. a list subclass that returns ``super().__len__() + 1``), the slice ``prev[:len(seq) % n]`` either drops a real value or includes a ``no_pad`` sentinel — silently bad output. The fix asserts that ``prev[end-1]`` is a real value and ``prev[end]`` is the sentinel before yielding the slice, raising ``LookupError`` when the invariant fails.
- **Fix commit**: `5a7e078c941c990dcaca53ac6920e5d5c0b1475f` — Raise in partition_all when length is invalid (#603)
- **Invariant violated**: When a sequence's ``__len__`` is inconsistent with its iterated contents, ``partition_all(n, seq)`` must raise ``LookupError`` rather than silently emitting tuples that contain ``no_pad`` sentinels or drop real elements.
- **How the mutation triggers**: The mutation drops the ``end-1``/``end`` sentinel check from the fast path. With a list subclass whose ``__len__`` is off-by-one, ``len(seq) % n`` lands at the wrong slice boundary and the function yields a tuple containing the internal ``no_pad`` sentinel (or drops a value).

### 8. topk_zero_key_falsy

- **Variant**: `topk_zero_key_falsy_dd87e4f_1`
- **Location**: `toolz/itertoolz.py:990` (inside `topk`)
- **Property**: `TopkZeroKeyAccepted`
- **Witness(es)**:
  - `witness_topk_zero_key_accepted_case_basic` — topk(2, [(0,4),(1,3),(2,2),(3,1),(4,0)], 0) — bug TypeErrors, fix returns the two highest-zeroth-field tuples
- **Source**: internal — Fix topk to work with 0 for key
  > ``topk(k, seq, key=0)`` should sort tuples by their first element, but the buggy guard ``if key and not callable(key)`` treats ``key=0`` as falsy and skips the ``getter(0)`` conversion. ``key=0`` then propagates to ``heapq.nlargest`` as a non-callable integer, which raises ``TypeError: 'int' object is not callable``. The fix uses ``if key is not None and not callable(key)`` so integer indexers are honoured.
- **Fix commit**: `dd87e4f20f6ef591a57f3d28f43c1d1eb1318794` — Fix topk to work with 0 for key
- **Invariant violated**: ``topk(k, seq, key=0)`` ranks tuples in ``seq`` by their zeroth field, never raising — i.e. the integer 0 is a valid key indexer.
- **How the mutation triggers**: The mutation reverts ``key is not None`` to ``key`` (truthiness). ``key=0`` is falsy, so ``getter(0)`` is never wrapped and ``heapq.nlargest`` receives ``key=0``, which is not callable: TypeError.
