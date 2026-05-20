# toolz — ETNA Tasks

Total tasks: 16

## Task Index

| Task | Variant | Framework | Property | Witness |
|------|---------|-----------|----------|---------|
| 001 | `accumulate_iter_double_consume_1d78a46_1` | hypothesis | `AccumulateOnIterators` | `witness_accumulate_on_iterators_case_basic` |
| 002 | `accumulate_iter_double_consume_1d78a46_1` | crosshair | `AccumulateOnIterators` | `witness_accumulate_on_iterators_case_basic` |
| 003 | `dissoc_missing_key_keyerror_46b1726_1` | hypothesis | `DissocMissingKeyOk` | `witness_dissoc_missing_key_ok_case_basic` |
| 004 | `dissoc_missing_key_keyerror_46b1726_1` | crosshair | `DissocMissingKeyOk` | `witness_dissoc_missing_key_ok_case_basic` |
| 005 | `fold_chunksize_one_e9c2724_1` | hypothesis | `FoldChunksizeOneRejected` | `witness_fold_chunksize_one_rejected_case_basic` |
| 006 | `fold_chunksize_one_e9c2724_1` | crosshair | `FoldChunksizeOneRejected` | `witness_fold_chunksize_one_rejected_case_basic` |
| 007 | `isdistinct_iter_broken_060cc4b_1` | hypothesis | `IsdistinctOnIterators` | `witness_isdistinct_on_iterators_case_basic` |
| 008 | `isdistinct_iter_broken_060cc4b_1` | crosshair | `IsdistinctOnIterators` | `witness_isdistinct_on_iterators_case_basic` |
| 009 | `join_iteritems_namerror_80ae197_1` | hypothesis | `JoinRightDefaultIterates` | `witness_join_right_default_iterates_case_basic` |
| 010 | `join_iteritems_namerror_80ae197_1` | crosshair | `JoinRightDefaultIterates` | `witness_join_right_default_iterates_case_basic` |
| 011 | `merge_with_mapping_typecheck_c696ac6_1` | hypothesis | `MergeWithCustomMapping` | `witness_merge_with_custom_mapping_case_basic` |
| 012 | `merge_with_mapping_typecheck_c696ac6_1` | crosshair | `MergeWithCustomMapping` | `witness_merge_with_custom_mapping_case_basic` |
| 013 | `partition_all_invalid_length_5a7e078_1` | hypothesis | `PartitionAllValidatesLength` | `witness_partition_all_validates_length_case_off_by_one` |
| 014 | `partition_all_invalid_length_5a7e078_1` | crosshair | `PartitionAllValidatesLength` | `witness_partition_all_validates_length_case_off_by_one` |
| 015 | `topk_zero_key_falsy_dd87e4f_1` | hypothesis | `TopkZeroKeyAccepted` | `witness_topk_zero_key_accepted_case_basic` |
| 016 | `topk_zero_key_falsy_dd87e4f_1` | crosshair | `TopkZeroKeyAccepted` | `witness_topk_zero_key_accepted_case_basic` |

## Witness Catalog

- `witness_accumulate_on_iterators_case_basic` — accumulate(add, iter([1,2,3])) — bug returns [1,4], fix returns [1,3,6]
- `witness_dissoc_missing_key_ok_case_basic` — 5-key dict, drop one missing key (fast path) — bug raises KeyError, fix returns the dict
- `witness_fold_chunksize_one_rejected_case_basic` — fold(add, [1,2,3,4], chunksize=1) must raise; bug returns silently
- `witness_isdistinct_on_iterators_case_basic` — isdistinct(iter([1,2,3])) — bug TypeErrors, fix returns True
- `witness_join_right_default_iterates_case_basic` — Full outer join with one unmatched left key — bug NameErrors, fix yields the unmatched pair
- `witness_merge_with_custom_mapping_case_basic` — Custom Mapping with one key — bug TypeErrors, fix returns {key: func([value])}
- `witness_partition_all_validates_length_case_off_by_one` — List subclass whose __len__ over-reports by one — fix raises, bug emits sentinel
- `witness_topk_zero_key_accepted_case_basic` — topk(2, [(0,4),(1,3),(2,2),(3,1),(4,0)], 0) — bug TypeErrors, fix returns the two highest-zeroth-field tuples
