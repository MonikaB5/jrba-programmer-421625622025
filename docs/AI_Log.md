# Responsible AI Usage Log

Student: Monika  
Register number: 421625622025  
Sheet name to create in Google Sheets: `SP_421625622025_AI_Log`  
Tab name: `AI_Log`

| S.No | Task | AI tool | Prompt I typed | What the AI gave | How I checked it | Correct? |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Task 1 | ChatGPT | Explain Binary Search and give a Python example. | An iterative low/high/mid search returning the index or -1. | Compared with the PDF example `[3,8,15,21,34] -> 3` and ran `test_binary_search_finds_target`. | Yes |
| 2 | Task 1 | ChatGPT | Explain Merge Sort and how to keep it stable without mutating the input. | Recursive splitting and merging with `<=` so left-side equals stay first. | Ran `test_merge_sort_returns_new_stable_list` and confirmed the original list was unchanged. | Yes |
| 3 | Task 2 | ChatGPT | Explain inheritance for Standard, Express and Fragile parcels. | A `Parcel` base class with subclasses; `FragileParcel` extends `StandardParcel`. | Checked charges 100, 90, 105 and 305 rupees against the PDF pricing rules. | Yes |
| 4 | Task 3 | ChatGPT | Show how to read a CSV with DictReader and strip spaces. | A `csv.DictReader` loop with cleaned fields and per-row validation. | Ran the summary command and got 11 valid bookings, 7 rejected rows and Rs 2085. | Yes |
| 5 | Task 4 | ChatGPT | Explain mutable default arguments in Python. | A default `[]` is created once and shared between calls. | Wrote `test_add_line_does_not_share_default_list`; it failed before the fix and passed after it. | Yes |
| 6 | Task 4 | ChatGPT | Help identify the six billing bugs. | Truncation, min weight, comma parsing, threshold order, shared default and skipped first line. | Created six failing tests, fixed one bug at a time and reran pytest until all 46 tests passed. | Yes |

## Reflection

1. AI helped me most when explaining Dijkstra's algorithm, inheritance and mutable default arguments in simple English.
2. One AI mistake was a heap comparison that kept the heaviest parcel at the root instead of the eviction candidate; the `top_k_heaviest` test caught it.
3. Next time I will verify every suggested algorithm with boundary tests before accepting it, especially tie cases and empty inputs.
