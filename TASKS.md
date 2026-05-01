# toolz — ETNA Tasks

Total tasks: 32

## Task Index

| Task | Variant | Framework | Property | Witness |
|------|---------|-----------|----------|---------|
| 001 | `accumulate_iter_double_consume_1d78a46_1` | proptest | `AccumulateOnIterators` | `witness_accumulate_on_iterators_case_basic` |
| 002 | `accumulate_iter_double_consume_1d78a46_1` | quickcheck | `AccumulateOnIterators` | `witness_accumulate_on_iterators_case_basic` |
| 003 | `accumulate_iter_double_consume_1d78a46_1` | crabcheck | `AccumulateOnIterators` | `witness_accumulate_on_iterators_case_basic` |
| 004 | `accumulate_iter_double_consume_1d78a46_1` | hegel | `AccumulateOnIterators` | `witness_accumulate_on_iterators_case_basic` |
| 005 | `dissoc_missing_key_keyerror_46b1726_1` | proptest | `DissocMissingKeyOk` | `witness_dissoc_missing_key_ok_case_basic` |
| 006 | `dissoc_missing_key_keyerror_46b1726_1` | quickcheck | `DissocMissingKeyOk` | `witness_dissoc_missing_key_ok_case_basic` |
| 007 | `dissoc_missing_key_keyerror_46b1726_1` | crabcheck | `DissocMissingKeyOk` | `witness_dissoc_missing_key_ok_case_basic` |
| 008 | `dissoc_missing_key_keyerror_46b1726_1` | hegel | `DissocMissingKeyOk` | `witness_dissoc_missing_key_ok_case_basic` |
| 009 | `fold_chunksize_one_e9c2724_1` | proptest | `FoldChunksizeOneRejected` | `witness_fold_chunksize_one_rejected_case_basic` |
| 010 | `fold_chunksize_one_e9c2724_1` | quickcheck | `FoldChunksizeOneRejected` | `witness_fold_chunksize_one_rejected_case_basic` |
| 011 | `fold_chunksize_one_e9c2724_1` | crabcheck | `FoldChunksizeOneRejected` | `witness_fold_chunksize_one_rejected_case_basic` |
| 012 | `fold_chunksize_one_e9c2724_1` | hegel | `FoldChunksizeOneRejected` | `witness_fold_chunksize_one_rejected_case_basic` |
| 013 | `isdistinct_iter_broken_060cc4b_1` | proptest | `IsdistinctOnIterators` | `witness_isdistinct_on_iterators_case_basic` |
| 014 | `isdistinct_iter_broken_060cc4b_1` | quickcheck | `IsdistinctOnIterators` | `witness_isdistinct_on_iterators_case_basic` |
| 015 | `isdistinct_iter_broken_060cc4b_1` | crabcheck | `IsdistinctOnIterators` | `witness_isdistinct_on_iterators_case_basic` |
| 016 | `isdistinct_iter_broken_060cc4b_1` | hegel | `IsdistinctOnIterators` | `witness_isdistinct_on_iterators_case_basic` |
| 017 | `join_iteritems_namerror_80ae197_1` | proptest | `JoinRightDefaultIterates` | `witness_join_right_default_iterates_case_basic` |
| 018 | `join_iteritems_namerror_80ae197_1` | quickcheck | `JoinRightDefaultIterates` | `witness_join_right_default_iterates_case_basic` |
| 019 | `join_iteritems_namerror_80ae197_1` | crabcheck | `JoinRightDefaultIterates` | `witness_join_right_default_iterates_case_basic` |
| 020 | `join_iteritems_namerror_80ae197_1` | hegel | `JoinRightDefaultIterates` | `witness_join_right_default_iterates_case_basic` |
| 021 | `merge_with_mapping_typecheck_c696ac6_1` | proptest | `MergeWithCustomMapping` | `witness_merge_with_custom_mapping_case_basic` |
| 022 | `merge_with_mapping_typecheck_c696ac6_1` | quickcheck | `MergeWithCustomMapping` | `witness_merge_with_custom_mapping_case_basic` |
| 023 | `merge_with_mapping_typecheck_c696ac6_1` | crabcheck | `MergeWithCustomMapping` | `witness_merge_with_custom_mapping_case_basic` |
| 024 | `merge_with_mapping_typecheck_c696ac6_1` | hegel | `MergeWithCustomMapping` | `witness_merge_with_custom_mapping_case_basic` |
| 025 | `partition_all_invalid_length_5a7e078_1` | proptest | `PartitionAllValidatesLength` | `witness_partition_all_validates_length_case_off_by_one` |
| 026 | `partition_all_invalid_length_5a7e078_1` | quickcheck | `PartitionAllValidatesLength` | `witness_partition_all_validates_length_case_off_by_one` |
| 027 | `partition_all_invalid_length_5a7e078_1` | crabcheck | `PartitionAllValidatesLength` | `witness_partition_all_validates_length_case_off_by_one` |
| 028 | `partition_all_invalid_length_5a7e078_1` | hegel | `PartitionAllValidatesLength` | `witness_partition_all_validates_length_case_off_by_one` |
| 029 | `topk_zero_key_falsy_dd87e4f_1` | proptest | `TopkZeroKeyAccepted` | `witness_topk_zero_key_accepted_case_basic` |
| 030 | `topk_zero_key_falsy_dd87e4f_1` | quickcheck | `TopkZeroKeyAccepted` | `witness_topk_zero_key_accepted_case_basic` |
| 031 | `topk_zero_key_falsy_dd87e4f_1` | crabcheck | `TopkZeroKeyAccepted` | `witness_topk_zero_key_accepted_case_basic` |
| 032 | `topk_zero_key_falsy_dd87e4f_1` | hegel | `TopkZeroKeyAccepted` | `witness_topk_zero_key_accepted_case_basic` |

## Witness Catalog

- `witness_accumulate_on_iterators_case_basic` — accumulate(add, iter([1,2,3])) — bug returns [1,4], fix returns [1,3,6]
- `witness_dissoc_missing_key_ok_case_basic` — 5-key dict, drop one missing key (fast path) — bug raises KeyError, fix returns the dict
- `witness_fold_chunksize_one_rejected_case_basic` — fold(add, [1,2,3,4], chunksize=1) must raise; bug returns silently
- `witness_isdistinct_on_iterators_case_basic` — isdistinct(iter([1,2,3])) — bug TypeErrors, fix returns True
- `witness_join_right_default_iterates_case_basic` — Full outer join with one unmatched left key — bug NameErrors, fix yields the unmatched pair
- `witness_merge_with_custom_mapping_case_basic` — Custom Mapping with one key — bug TypeErrors, fix returns {key: func([value])}
- `witness_partition_all_validates_length_case_off_by_one` — List subclass whose __len__ over-reports by one — fix raises, bug emits sentinel
- `witness_topk_zero_key_accepted_case_basic` — topk(2, [(0,4),(1,3),(2,2),(3,1),(4,0)], 0) — bug TypeErrors, fix returns the two highest-zeroth-field tuples
