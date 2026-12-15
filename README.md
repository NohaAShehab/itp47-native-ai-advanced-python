# Day 02 demos · Iteration and resources

Each demo is the exact code from the slides. Run them live, in this order, and compare with the output we got (timings will differ a little on your machine).

**Setup** (once):

```bash
uv venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

Shared helper files at the top of the folder: `corpus.txt`, `errors.py`.

| # | Demo | Slides | Run |
|---|---|---|---|
| 01 | `01_cover.py` | 1 · Advanced Python | `python 01_cover.py`<br>`mypy --strict 01_cover.py` |
| 02 | `02_warmup.py` | 3 · Warm-up: yesterday, and a hint of today | `python 02_warmup.py` |
| 03 | `03_warmup_mypy.py` | 3 · Warm-up: yesterday, and a hint of today | `mypy 03_warmup_mypy.py` |
| 04 | `04_gen_memory.py` | 7 · A million numbers, two ways | `python 04_gen_memory.py` |
| 05 | `05_iter_next.py` | 9 · iter() and next() | `python 05_iter_next.py` |
| 06 | `06_for_desugar.py` | 10 · What a for loop really does | `python 06_for_desugar.py` |
| 07 | `07_iter_class.py` | 12 · Writing an iterator class | `python 07_iter_class.py`<br>`mypy --strict 07_iter_class.py` |
| 08 | `08_exhaust/` | 13 · The one-pass trap | `bash run.sh` |
| 09 | `09_iterable_class.py` | 14 · An iterable you can loop over twice | `python 09_iterable_class.py`<br>`mypy --strict 09_iterable_class.py` |
| 10 | `10_itertools.py` | 15 · itertools: lazy building blocks | `python 10_itertools.py`<br>`mypy --strict 10_itertools.py` |
| 11 | `11_typing_iter.py` | 16 · Typing iteration: ask for the least | `python 11_typing_iter.py`<br>`mypy --strict 11_typing_iter.py` |
| 12 | `12_gen_basic.py` | 18 · yield pauses the function | `python 12_gen_basic.py`<br>`mypy --strict 12_gen_basic.py` |
| 13 | `13_pipeline.py` | 21 · The pipeline in code | `python 13_pipeline.py`<br>`mypy --strict 13_pipeline.py` |
| 14 | `14_yield_from.py` | 22 · yield from: delegate to another iterator | `python 14_yield_from.py`<br>`mypy --strict 14_yield_from.py` |
| 15 | `15_infinite.py` | 23 · Infinite generators | `python 15_infinite.py`<br>`mypy --strict 15_infinite.py` |
| 16 | `16_gen_state.py` | 24 · Iterator[T] or Generator[T]? | `python 16_gen_state.py`<br>`mypy --strict 16_gen_state.py` |
| 17 | `17_quiz_iter.py` | 25 · Quiz: iterators and generators | `python 17_quiz_iter.py` |
| 18 | `18_timer.py` | 28 · A context manager class | `python 18_timer.py`<br>`mypy --strict 18_timer.py` |
| 19 | `19_exit_args.py` | 29 · __exit__ sees the exception | `python 19_exit_args.py` |
| 20 | `20_exit_true.py` | 30 · Returning True swallows the error | `python 20_exit_true.py` |
| 21 | `21_cm_decorator.py` | 31 · @contextmanager: a generator does the job | `python 21_cm_decorator.py`<br>`mypy --strict 21_cm_decorator.py` |
| 22 | `22_contextlib_tools.py` | 32 · Ready-made: suppress and nullcontext | `python 22_contextlib_tools.py`<br>`mypy --strict 22_contextlib_tools.py` |
| 23 | `23_exitstack.py` | 33 · ExitStack: any number of resources | `python 23_exitstack.py`<br>`mypy --strict 23_exitstack.py` |
| 24 | `24_exitstack_fail.py` | 34 · ExitStack when opening fails halfway | `python 24_exitstack_fail.py`<br>`mypy --strict 24_exitstack_fail.py` |
| 25 | `25_hierarchy.py` | 37 · One base class per library | `python 25_hierarchy.py`<br>`mypy --strict 25_hierarchy.py` |
| 26 | `26_raise_from.py` | 38 · raise ... from e: keep the cause | `python 26_raise_from.py` |
| 27 | `27_context_chain.py` | 39 · When the handler itself fails | `python 27_context_chain.py` |
| 28 | `28_add_note.py` | 40 · from None and add_note | `python 28_add_note.py` |
| 29 | `29_from_none.py` | 40 · from None and add_note | `python 29_from_none.py` |
| 30 | `30_group.py` | 41 · ExceptionGroup and except* | `python 30_group.py`<br>`mypy --strict 30_group.py` |
| 31 | `31_group_tb.py` | 41 · ExceptionGroup and except* | `python 31_group_tb.py` |
| 32 | `32_logging_exc.py` | 42 · Log it with the traceback | `python 32_logging_exc.py`<br>`mypy --strict 32_logging_exc.py` |
| 33 | `33_eafp.py` | 43 · LBYL or EAFP? | `python 33_eafp.py` |
| 34 | `34_quiz_cm.py` | 44 · Quiz: context managers and exceptions | `python 34_quiz_cm.py` |
| 35 | `35_finally_return.py` | 46 · finally runs last, and can lie | `python 35_finally_return.py` |
| 36 | `36_order.py` | 46 · finally runs last, and can lie | `python 36_order.py` |
| 37 | `37_gen_cleanup.py` | 47 · Generators clean up too | `python 37_gen_cleanup.py`<br>`mypy --strict 37_gen_cleanup.py` |
| 38 | `38_leak/` | 48 · Leaks you can see: -X dev | `bash run.sh` |
| 39 | `39_atomic/` | 49 · Atomic writes: all or nothing | `bash run.sh` |
| 40 | `40_bug_hunt/` | 51 · Bug hunt: four bugs, one file | `bash run.sh` |

## 01 · Advanced Python

Slides 1 · `01_cover.py`

```bash
python 01_cover.py
mypy --strict 01_cover.py
```

<details><summary>Output we got</summary>

```text
Retrieval first, then generation.
Chunk long documents before embedding.
[mypy] Success: no issues found in 1 source file
```
</details>

## 02 · Warm-up: yesterday, and a hint of today

Slides 3 · `02_warmup.py`

```bash
python 02_warmup.py
```

<details><summary>Output we got</summary>

```text
FrozenInstanceError
42
['A', 'B'] []
[(1, 'a'), (2, 'b')]
```
</details>

## 03 · Warm-up: yesterday, and a hint of today

Slides 3 · `03_warmup_mypy.py`

```bash
mypy 03_warmup_mypy.py
```

<details><summary>Output we got</summary>

```text
[mypy] warm.py:2: error: Unsupported operand types for + ("None" and "int")  [operator]
warm.py:2: note: Left operand is of type "int | None"
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 04 · A million numbers, two ways

Slides 7 · `04_gen_memory.py`

```bash
python 04_gen_memory.py
```

<details><summary>Output we got</summary>

```text
8448728 bytes
208 bytes
True
```
</details>

## 05 · iter() and next()

Slides 9 · `05_iter_next.py`

```bash
python 05_iter_next.py
```

<details><summary>Output we got</summary>

```text
list_iterator
the
model
learns
Traceback (most recent call last):
  File "iter_next.py", line 7, in <module>
    print(next(it))
          ~~~~^^^^
StopIteration
```
</details>

## 06 · What a for loop really does

Slides 10 · `06_for_desugar.py`

```bash
python 06_for_desugar.py
```

<details><summary>Output we got</summary>

```text
THE
MODEL
LEARNS
```
</details>

## 07 · Writing an iterator class

Slides 12 · `07_iter_class.py`

```bash
python 07_iter_class.py
mypy --strict 07_iter_class.py
```

<details><summary>Output we got</summary>

```text
['a', 'b']
['c', 'd']
['e']
[mypy] Success: no issues found in 1 source file
```
</details>

## 08 · The one-pass trap

Slides 13 · `08_exhaust/`

```bash
cd 08_exhaust/
bash run.sh        # or run the commands one by one:
# python exhaust.py
```

<details><summary>Output we got</summary>

```text
[['a', 'b'], ['c']]
[]
0.9
empty
```
</details>

## 09 · An iterable you can loop over twice

Slides 14 · `09_iterable_class.py`

```bash
python 09_iterable_class.py
mypy --strict 09_iterable_class.py
```

<details><summary>Output we got</summary>

```text
['doc a', 'doc b']
['doc a', 'doc b']
False
[mypy] Success: no issues found in 1 source file
```
</details>

## 10 · itertools: lazy building blocks

Slides 15 · `10_itertools.py`

```bash
python 10_itertools.py
mypy --strict 10_itertools.py
```

<details><summary>Output we got</summary>

```text
[100, 101, 102]
['a', 'b', 'c', 'd', 'e']
[(0, 1, 2), (3, 4, 5), (6,)]
[('a', 0), ('b', 1), ('c', 2)]
[('a', 1), ('b', 2)]
[mypy] Success: no issues found in 1 source file
```
</details>

## 11 · Typing iteration: ask for the least

Slides 16 · `11_typing_iter.py`

```bash
python 11_typing_iter.py
mypy --strict 11_typing_iter.py
```

<details><summary>Output we got</summary>

```text
3 3
b
Traceback (most recent call last):
  File "types_iter.py", line 14, in <module>
    print(middle(upper_all(["a", "b"])))
          ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "types_iter.py", line 7, in middle
    return docs[len(docs) // 2]
                ~~~^^^^^^
TypeError: object of type 'generator' has no len()
[mypy] types_iter.py:14: error: Argument 1 to "middle" has incompatible type "Iterator[str]"; expected "Sequence[str]"  [arg-type]
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 12 · yield pauses the function

Slides 18 · `12_gen_basic.py`

```bash
python 12_gen_basic.py
mypy --strict 12_gen_basic.py
```

<details><summary>Output we got</summary>

```text
generator
start
3
done
[2, 1]
[mypy] Success: no issues found in 1 source file
```
</details>

## 13 · The pipeline in code

Slides 21 · `13_pipeline.py`

```bash
python 13_pipeline.py
mypy --strict 13_pipeline.py
```

<details><summary>Output we got</summary>

```text
['retrieval', 'first,', 'then', 'generation', 'chunk', 'long', 'documents']
[mypy] Success: no issues found in 1 source file
```
</details>

## 14 · yield from: delegate to another iterator

Slides 22 · `14_yield_from.py`

```bash
python 14_yield_from.py
mypy --strict 14_yield_from.py
```

<details><summary>Output we got</summary>

```text
model.name      bert
model.dropout   0.1
train.lr        0.0003
train.epochs    3
[mypy] Success: no issues found in 1 source file
```
</details>

## 15 · Infinite generators

Slides 23 · `15_infinite.py`

```bash
python 15_infinite.py
mypy --strict 15_infinite.py
```

<details><summary>Output we got</summary>

```text
chunk-0000 chunk-0001
['chunk-0002', 'chunk-0003', 'chunk-0004']
[('a', 'doc-0000'), ('b', 'doc-0001')]
[mypy] Success: no issues found in 1 source file
```
</details>

## 16 · Iterator[T] or Generator[T]?

Slides 24 · `16_gen_state.py`

```bash
python 16_gen_state.py
mypy --strict 16_gen_state.py
```

<details><summary>Output we got</summary>

```text
GEN_CREATED
GEN_SUSPENDED
GEN_CLOSED
[mypy] Success: no issues found in 1 source file
```
</details>

## 17 · Quiz: iterators and generators

Slides 25 · `17_quiz_iter.py`

```bash
python 17_quiz_iter.py
```

<details><summary>Output we got</summary>

```text
True [4]
6 0
[(1, 3), (2, 4)] []
empty
generator
```
</details>

## 18 · A context manager class

Slides 28 · `18_timer.py`

```bash
python 18_timer.py
mypy --strict 18_timer.py
```

<details><summary>Output we got</summary>

```text
embed: 0.20s
0.2
[mypy] Success: no issues found in 1 source file
```
</details>

## 19 · __exit__ sees the exception

Slides 29 · `19_exit_args.py`

```bash
python 19_exit_args.py
```

<details><summary>Output we got</summary>

```text
enter
working
exit with None
enter
exit with ZeroDivisionError
Traceback (most recent call last):
  File "report.py", line 12, in <module>
    print(1 / 0)
          ~~^~~
ZeroDivisionError: division by zero
```
</details>

## 20 · Returning True swallows the error

Slides 30 · `20_exit_true.py`

```bash
python 20_exit_true.py
```

<details><summary>Output we got</summary>

```text
before
after: no error was raised
```
</details>

## 21 · @contextmanager: a generator does the job

Slides 31 · `21_cm_decorator.py`

```bash
python 21_cm_decorator.py
mypy --strict 21_cm_decorator.py
```

<details><summary>Output we got</summary>

```text
runs
training crashed | back in cm_decorator
[mypy] Success: no issues found in 1 source file
```
</details>

## 22 · Ready-made: suppress and nullcontext

Slides 32 · `22_contextlib_tools.py`

```bash
python 22_contextlib_tools.py
mypy --strict 22_contextlib_tools.py
```

<details><summary>Output we got</summary>

```text
cache cleared
saved a
saved b
[mypy] Success: no issues found in 1 source file
```
</details>

## 23 · ExitStack: any number of resources

Slides 33 · `23_exitstack.py`

```bash
python 23_exitstack.py
mypy --strict 23_exitstack.py
```

<details><summary>Output we got</summary>

```text
open: 3
callbacks run first (last in, first out)
open: 0
[mypy] Success: no issues found in 1 source file
```
</details>

## 24 · ExitStack when opening fails halfway

Slides 34 · `24_exitstack_fail.py`

```bash
python 24_exitstack_fail.py
mypy --strict 24_exitstack_fail.py
```

<details><summary>Output we got</summary>

```text
failed: missing/c.txt
closed: [True, True]
[mypy] Success: no issues found in 1 source file
```
</details>

## 25 · One base class per library

Slides 37 · `25_hierarchy.py`

```bash
python 25_hierarchy.py
mypy --strict 25_hierarchy.py
```

<details><summary>Output we got</summary>

```text
LoadError | docs.jsonl:3: invalid JSON
line 3
['LoadError', 'DocpipeError', 'Exception', 'BaseException', 'object']
[mypy] Success: no issues found in 1 source file
```
</details>

## 26 · raise ... from e: keep the cause

Slides 38 · `26_raise_from.py`

```bash
python 26_raise_from.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "parse.py", line 6, in parse
    return json.loads(line)
           ~~~~~~~~~~^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/json/decoder.py", line 361, in raw_decode
    obj, end = self.scan_once(s, idx)
               ~~~~~~~~~~~~~~^^^^^^^^
json.decoder.JSONDecodeError: Illegal trailing comma before end of object: line 1 column 9 (char 8)

The above exception was the direct cause of the following exception:
… (8 more lines)
```
</details>

## 27 · When the handler itself fails

Slides 39 · `27_context_chain.py`

```bash
python 27_context_chain.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "handler_bug.py", line 5, in parse
    return json.loads(line)
           ~~~~~~~~~~^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/json/decoder.py", line 361, in raw_decode
    obj, end = self.scan_once(s, idx)
               ~~~~~~~~~~~~~~^^^^^^^^
json.decoder.JSONDecodeError: Illegal trailing comma before end of object: line 1 column 9 (char 8)

During handling of the above exception, another exception occurred:
… (9 more lines)
```
</details>

## 28 · from None and add_note

Slides 40 · `28_add_note.py`

```bash
python 28_add_note.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "note.py", line 8, in <module>
    read_epochs("3.5", "config.yaml")
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "note.py", line 3, in read_epochs
    return int(raw)
ValueError: invalid literal for int() with base 10: '3.5'
while reading epochs from config.yaml
```
</details>

## 29 · from None and add_note

Slides 40 · `29_from_none.py`

```bash
python 29_from_none.py
```

<details><summary>Output we got</summary>

```text
ConfigError('epochs is missing') None True
Traceback (most recent call last):
  File "from_none.py", line 13, in <module>
    epochs({})
    ~~~~~~^^^^
  File "from_none.py", line 7, in epochs
    raise ConfigError("epochs is missing") from None
errors.ConfigError: epochs is missing
```
</details>

## 30 · ExceptionGroup and except*

Slides 41 · `30_group.py`

```bash
python 30_group.py
mypy --strict 30_group.py
```

<details><summary>Output we got</summary>

```text
missing: ['record 1: no text', 'record 3: no text']
blank:   ['record 2: blank text']
[mypy] Success: no issues found in 1 source file
```
</details>

## 31 · ExceptionGroup and except*

Slides 41 · `31_group_tb.py`

```bash
python 31_group_tb.py
```

<details><summary>Output we got</summary>

```text
  + Exception Group Traceback (most recent call last):
  |   File "group_tb.py", line 1, in <module>
  |     raise ExceptionGroup("invalid records", [KeyError("record 1: no text"),
  |                                              ValueError("record 2: blank text")])
  | ExceptionGroup: invalid records (2 sub-exceptions)
  +-+---------------- 1 ----------------
    | KeyError: 'record 1: no text'
    +---------------- 2 ----------------
    | ValueError: record 2: blank text
    +------------------------------------
```
</details>

## 32 · Log it with the traceback

Slides 42 · `32_logging_exc.py`

```bash
python 32_logging_exc.py
mypy --strict 32_logging_exc.py
```

<details><summary>Output we got</summary>

```text
12 None
ERROR docpipe: record 2 skipped
Traceback (most recent call last):
  File "log_exc.py", line 8, in load
    return int(raw)
ValueError: invalid literal for int() with base 10: 'twelve'
[mypy] Success: no issues found in 1 source file
```
</details>

## 33 · LBYL or EAFP?

Slides 43 · `33_eafp.py`

```bash
python 33_eafp.py
```

<details><summary>Output we got</summary>

```text
using default epochs: ValueError
0.001 10
```
</details>

## 34 · Quiz: context managers and exceptions

Slides 44 · `34_quiz_cm.py`

```bash
python 34_quiz_cm.py
```

<details><summary>Output we got</summary>

```text
B
2
1
None None
ZeroDivisionError
False
```
</details>

## 35 · finally runs last, and can lie

Slides 46 · `35_finally_return.py`

```bash
python 35_finally_return.py
```

<details><summary>Output we got</summary>

```text
saved
finally_return.py:5: SyntaxWarning: 'return' in a 'finally' block
  return "saved"          # swallows the OSError!
```
</details>

## 36 · finally runs last, and can lie

Slides 46 · `36_order.py`

```bash
python 36_order.py
```

<details><summary>Output we got</summary>

```text
try
finally
from try
```
</details>

## 37 · Generators clean up too

Slides 47 · `37_gen_cleanup.py`

```bash
python 37_gen_cleanup.py
mypy --strict 37_gen_cleanup.py
```

<details><summary>Output we got</summary>

```text
open big.jsonl
close big.jsonl
after the loop
open other.jsonl
close other.jsonl
[mypy] Success: no issues found in 1 source file
```
</details>

## 38 · Leaks you can see: -X dev

Slides 48 · `38_leak/`

```bash
cd 38_leak/
bash run.sh        # or run the commands one by one:
# python -X dev leak.py
```

<details><summary>Output we got</summary>

```text
$ python -X dev leak.py
6
leak.py:5: ResourceWarning: unclosed file <_io.TextIOWrapper name='corpus.txt' mode='r' encoding='utf-8'>
  print(count_lines("corpus.txt"))
ResourceWarning: Enable tracemalloc to get the object allocation traceback
```
</details>

## 39 · Atomic writes: all or nothing

Slides 49 · `39_atomic/`

```bash
cd 39_atomic/
bash run.sh        # or run the commands one by one:
# python demo.py
# mypy --strict demo.py
```

<details><summary>Output we got</summary>

```text
['chunk', '1', 'chunk', '2']
temp files left: []
[mypy] Success: no issues found in 1 source file
```
</details>

## 40 · Bug hunt: four bugs, one file

Slides 51 · `40_bug_hunt/`

```bash
cd 40_bug_hunt/
bash run.sh        # or run the commands one by one:
# mypy count_en.py
# python -X dev count_en.py
```

<details><summary>Output we got</summary>

```text
[mypy] count_en.py:12: error: Missing return statement  [return]
Found 1 error in 1 file (checked 1 source file)
$ python -X dev count_en.py
3 records
None english
count_en.py:16: ResourceWarning: unclosed file <_io.TextIOWrapper name='docs.jsonl' mode='r' encoding='utf-8'>
  print(len(list(records)), "records")
ResourceWarning: Enable tracemalloc to get the object allocation traceback
```
</details>
