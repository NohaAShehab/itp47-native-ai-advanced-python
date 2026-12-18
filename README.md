# Day 04 demos · Async I/O and concurrency

Each demo is the exact code from the slides. Run them live, in this order, and compare with the output we got (timings will differ a little on your machine).

**Setup** (once):

```bash
uv venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

Shared helper files at the top of the folder: `api.py`, `server.py`.

| # | Demo | Slides | Run |
|---|---|---|---|
| 01 | `01_why.py` | 1, 7 · Advanced Python | `python 01_why.py`<br>`mypy --strict 01_why.py` |
| 02 | `02_quiz_warm.py` | 3 · Warm-up: yesterday, and a hint of today | `python 02_quiz_warm.py` |
| 03 | `03_coro.py` | 10 · async def makes a coroutine | `python 03_coro.py`<br>`mypy --strict 03_coro.py` |
| 04 | `04_forgot.py` | 11 · Forget await, get a warning | `python 04_forgot.py`<br>`mypy --strict 04_forgot.py` |
| 05 | `05_one_after.py` | 12 · A stand-in for a network call | `python 05_one_after.py`<br>`mypy --strict 05_one_after.py` |
| 06 | `06_gather.py` | 13 · gather: wait for both at once | `python 06_gather.py`<br>`mypy --strict 06_gather.py` |
| 07 | `07_create_task.py` | 16 · create_task: start now, await later | `python 07_create_task.py`<br>`mypy --strict 07_create_task.py` |
| 08 | `08_taskgroup.py` | 17 · TaskGroup: structured concurrency | `python 08_taskgroup.py`<br>`mypy --strict 08_taskgroup.py` |
| 09 | `09_taskgroup_err.py` | 18 · When one task fails | `python 09_taskgroup_err.py`<br>`mypy --strict 09_taskgroup_err.py` |
| 10 | `10_gather_exc.py` | 19 · gather(return_exceptions=True) | `python 10_gather_exc.py`<br>`mypy --strict 10_gather_exc.py` |
| 11 | `11_as_completed.py` | 20 · as_completed: fastest first | `python 11_as_completed.py`<br>`mypy --strict 11_as_completed.py` |
| 12 | `12_semaphore.py` | 21 · Semaphore: a concurrency limit | `python 12_semaphore.py`<br>`mypy --strict 12_semaphore.py` |
| 13 | `13_timeout.py` | 24 · asyncio.timeout: stop waiting | `python 13_timeout.py`<br>`mypy --strict 13_timeout.py` |
| 14 | `14_deadline.py` | 25 · Per request, and for the whole batch | `python 14_deadline.py`<br>`mypy --strict 14_deadline.py` |
| 15 | `15_cancel.py` | 26 · Cancellation is a request | `python 15_cancel.py`<br>`mypy --strict 15_cancel.py` |
| 16 | `16_quiz_cancel.py` | 28 · Cancellation, predicted | `python 16_quiz_cancel.py` |
| 17 | `17_blocking.py` | 30 · One blocking call stops everything | `python 17_blocking.py`<br>`mypy --strict 17_blocking.py` |
| 18 | `18_debug.py` | 31 · Debug mode finds blocking code | `python 18_debug.py`<br>`mypy --strict 18_debug.py` |
| 19 | `19_to_thread.py` | 32 · asyncio.to_thread for blocking libraries | `python 19_to_thread.py`<br>`mypy --strict 19_to_thread.py` |
| 20 | `20_cpu.py` | 33 · CPU-bound work: processes | `python 20_cpu.py`<br>`mypy --strict 20_cpu.py` |
| 21 | `21_async_gen.py` | 34 · async for: streaming results | `python 21_async_gen.py`<br>`mypy --strict 21_async_gen.py` |
| 22 | `22_async_cm.py` | 35 · async with: open and close politely | `python 22_async_cm.py`<br>`mypy --strict 22_async_cm.py` |
| 23 | `23_boundary.py` | 36 · One asyncio.run, at the top | `python 23_boundary.py`<br>`mypy --strict 23_boundary.py` |
| 24 | `24_httpx.py` | 39, 40 · httpx.AsyncClient | `python 24_httpx.py`<br>`mypy --strict 24_httpx.py` |
| 25 | `25_experiment.py` | 42 · Experiment: does more concurrency help? | `python 25_experiment.py`<br>`mypy --strict 25_experiment.py` |
| 26 | `26_bug_hunt.py` | 46 · Bug hunt: three bugs, one report | `python 26_bug_hunt.py`<br>`mypy --strict 26_bug_hunt.py` |

## 01 · Advanced Python

Slides 1, 7 · `01_why.py`

```bash
python 01_why.py
mypy --strict 01_why.py
```

<details><summary>Output we got</summary>

```text
one_by_one  10 docs in 2.24 s
all_at_once 10 docs in 0.22 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 02 · Warm-up: yesterday, and a hint of today

Slides 3 · `02_quiz_warm.py`

```bash
python 02_quiz_warm.py
```

<details><summary>Output we got</summary>

```text
coroutine
1.0
0.5
```
</details>

## 03 · async def makes a coroutine

Slides 10 · `03_coro.py`

```bash
python 03_coro.py
mypy --strict 03_coro.py
```

<details><summary>Output we got</summary>

```text
<coroutine object embed at 0x7f3658279220>
[0.5, 0.5]
[mypy] Success: no issues found in 1 source file
```
</details>

## 04 · Forget await, get a warning

Slides 11 · `04_forgot.py`

```bash
python 04_forgot.py
mypy --strict 04_forgot.py
```

<details><summary>Output we got</summary>

```text
<coroutine object save at 0x7f3766ec1220>
save.py:10: RuntimeWarning: coroutine 'save' was never awaited
  save("rag-intro")                     # forgot await
RuntimeWarning: Enable tracemalloc to get the object allocation traceback
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/asyncio/events.py:94: RuntimeWarning: coroutine 'save' was never awaited
  self._context.run(self._callback, *self._args)
RuntimeWarning: Enable tracemalloc to get the object allocation traceback
[mypy] save.py:10: error: Value of type "Coroutine[Any, Any, str]" must be used  [unused-coroutine]
save.py:10: note: Are you missing an await?
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 05 · A stand-in for a network call

Slides 12 · `05_one_after.py`

```bash
python 05_one_after.py
mypy --strict 05_one_after.py
```

<details><summary>Output we got</summary>

```text
start rag
end   rag
start chunks
end   chunks
RAG CHUNKS 0.5 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 06 · gather: wait for both at once

Slides 13 · `06_gather.py`

```bash
python 06_gather.py
mypy --strict 06_gather.py
```

<details><summary>Output we got</summary>

```text
start rag
start chunks
end   chunks
end   rag
RAG CHUNKS 0.3 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 07 · create_task: start now, await later

Slides 16 · `07_create_task.py`

```bash
python 07_create_task.py
mypy --strict 07_create_task.py
```

<details><summary>Output we got</summary>

```text
created, done? False
start chunks
start rag
end   chunks
end   rag
RAG CHUNKS 0.3 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 08 · TaskGroup: structured concurrency

Slides 17 · `08_taskgroup.py`

```bash
python 08_taskgroup.py
mypy --strict 08_taskgroup.py
```

<details><summary>Output we got</summary>

```text
start rag
start chunks
start eval
end   chunks
end   eval
end   rag
{'rag': 'RAG', 'chunks': 'CHUNKS', 'eval': 'EVAL'}
[mypy] Success: no issues found in 1 source file
```
</details>

## 09 · When one task fails

Slides 18 · `09_taskgroup_err.py`

```bash
python 09_taskgroup_err.py
mypy --strict 09_taskgroup_err.py
```

<details><summary>Output we got</summary>

```text
start rag
start missing-7
start slow
end   rag
failed: ['missing-7: 404']
done in 0.2 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 10 · gather(return_exceptions=True)

Slides 19 · `10_gather_exc.py`

```bash
python 10_gather_exc.py
mypy --strict 10_gather_exc.py
```

<details><summary>Output we got</summary>

```text
start rag
start missing-7
start eval
end   rag
end   eval
str         RAG
LookupError missing-7: 404
str         EVAL
[mypy] Success: no issues found in 1 source file
```
</details>

## 11 · as_completed: fastest first

Slides 20 · `11_as_completed.py`

```bash
python 11_as_completed.py
mypy --strict 11_as_completed.py
```

<details><summary>Output we got</summary>

```text
start eval
start rag
start chunks
end   chunks
got CHUNKS
end   eval
got EVAL
end   rag
got RAG
[mypy] Success: no issues found in 1 source file
```
</details>

## 12 · Semaphore: a concurrency limit

Slides 21 · `12_semaphore.py`

```bash
python 12_semaphore.py
mypy --strict 12_semaphore.py
```

<details><summary>Output we got</summary>

```text
20 calls, at most 4 at once, 0.5 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 13 · asyncio.timeout: stop waiting

Slides 24 · `13_timeout.py`

```bash
python 13_timeout.py
mypy --strict 13_timeout.py
```

<details><summary>Output we got</summary>

```text
start slow-model
timeout: gave up after 0.5 s
start slow-index
wait_for: gave up after 0.5 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 14 · Per request, and for the whole batch

Slides 25 · `14_deadline.py`

```bash
python 14_deadline.py
mypy --strict 14_deadline.py
```

<details><summary>Output we got</summary>

```text
{'rag': 'ok', 'eval': 'ok', 'chunks': 'timed out', 'slow': 'timed out'}
{'rag': 'ok', 'eval': 'ok', 'chunks': 'ok', '(batch)': 'deadline hit'}
[mypy] Success: no issues found in 1 source file
```
</details>

## 15 · Cancellation is a request

Slides 26 · `15_cancel.py`

```bash
python 15_cancel.py
mypy --strict 15_cancel.py
```

<details><summary>Output we got</summary>

```text
working...
cancelled: saving progress
finally: connection closed
task.cancelled() = True
[mypy] Success: no issues found in 1 source file
```
</details>

## 16 · Cancellation, predicted

Slides 28 · `16_quiz_cancel.py`

```bash
python 16_quiz_cancel.py
```

<details><summary>Output we got</summary>

```text
CancelledError is an Exception: False
asyncio.TimeoutError is TimeoutError: True
TimeoutError after 0.2 s
slow: cancelled
ExceptionGroup 1
```
</details>

## 17 · One blocking call stops everything

Slides 30 · `17_blocking.py`

```bash
python 17_blocking.py
mypy --strict 17_blocking.py
```

<details><summary>Output we got</summary>

```text
bad  5 calls in 1.0 s
good 5 calls in 0.2 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 18 · Debug mode finds blocking code

Slides 31 · `18_debug.py`

```bash
python 18_debug.py
mypy --strict 18_debug.py
```

<details><summary>Output we got</summary>

```text
Executing <Task finished name='Task-1' coro=<tokenize() done, defined at debug.py:5> result=['retrieval', 'then', 'generation'] created at /root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/asyncio/runners.py:110> took 0.301 seconds
[mypy] Success: no issues found in 1 source file
```
</details>

## 19 · asyncio.to_thread for blocking libraries

Slides 32 · `19_to_thread.py`

```bash
python 19_to_thread.py
mypy --strict 19_to_thread.py
```

<details><summary>Output we got</summary>

```text
['report-0', 'report-1', 'report-2', 'report-3', 'report-4'] 0.2 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 20 · CPU-bound work: processes

Slides 33 · `20_cpu.py`

```bash
python 20_cpu.py
mypy --strict 20_cpu.py
```

<details><summary>Output we got</summary>

```text
CPU cores: 2
threads   0.86 s
processes 0.51 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 21 · async for: streaming results

Slides 34 · `21_async_gen.py`

```bash
python 21_async_gen.py
mypy --strict 21_async_gen.py
```

<details><summary>Output we got</summary>

```text
0.1 s  Retrieval
0.2 s  first,
0.3 s  then
0.4 s  generation.
[mypy] Success: no issues found in 1 source file
```
</details>

## 22 · async with: open and close politely

Slides 35 · `22_async_cm.py`

```bash
python 22_async_cm.py
mypy --strict 22_async_cm.py
```

<details><summary>Output we got</summary>

```text
open  vector-db
query vector-db
close vector-db
[mypy] Success: no issues found in 1 source file
```
</details>

## 23 · One asyncio.run, at the top

Slides 36 · `23_boundary.py`

```bash
python 23_boundary.py
mypy --strict 23_boundary.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "boundary.py", line 17, in <module>
    asyncio.run(main())
    ~~~~~~~~~~~^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/asyncio/runners.py", line 205, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/asyncio/runners.py", line 128, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/asyncio/base_events.py", line 719, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "boundary.py", line 14, in main
    print(fetch_sync())                   # ...called from async code
          ~~~~~~~~~~^^
… (9 more lines)
```
</details>

## 24 · httpx.AsyncClient

Slides 39, 40 · `24_httpx.py`

```bash
python 24_httpx.py
mypy --strict 24_httpx.py
```

<details><summary>Output we got</summary>

```text
Rag Intro
404 /docs/missing-7
500 /docs/broken-3
ReadTimeout after 0.5 s
[mypy] Success: no issues found in 1 source file
```
</details>

## 25 · Experiment: does more concurrency help?

Slides 42 · `25_experiment.py`

```bash
python 25_experiment.py
mypy --strict 25_experiment.py
```

<details><summary>Output we got</summary>

```text
concurrency  ideal  median  failed
          1   4.00    4.23       0
          2   2.00    2.17       0
          4   1.00    1.12       0
          8   0.50    0.61       0
         16   0.25    0.13      30
         32   0.12    0.16      30
[mypy] Success: no issues found in 1 source file
```
</details>

## 26 · Bug hunt: three bugs, one report

Slides 46 · `26_bug_hunt.py`

```bash
python 26_bug_hunt.py
mypy --strict 26_bug_hunt.py
```

<details><summary>Output we got</summary>

```text
fetched 4/4 in 0.8 s
[mypy] Success: no issues found in 1 source file
```
</details>
