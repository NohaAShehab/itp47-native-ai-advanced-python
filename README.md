# Day 01 demos · Typed interfaces

Each demo is the exact code from the slides. Run them live, in this order, and compare with the output we got (timings will differ a little on your machine).

**Setup** (once):

```bash
uv venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
uv pip install -r requirements.txt
```

| # | Demo | Slides | Run |
|---|---|---|---|
| 01 | `01_cover.py` | 1 · Advanced Python | `python 01_cover.py` |
| 02 | `02_warmup.py` | 3 · Warm-up: five lines from the fundamentals | `python 02_warmup.py` |
| 03 | `03_story.py` | 7 · A bug that passed every check | `python 03_story.py`<br>`mypy 03_story.py` |
| 04 | `04_not_enforced.py` | 10 · Hints are notes, not rules | `python 04_not_enforced.py`<br>`mypy 04_not_enforced.py` |
| 05 | `05_basics.py` | 13 · Annotating values and functions | `python 05_basics.py`<br>`mypy --strict 05_basics.py` |
| 06 | `06_collections.py` | 14 · Collections say what is inside | `python 06_collections.py`<br>`mypy 06_collections.py` |
| 07 | `07_optional.py` | 15 · X | None: the value might be missing | `python 07_optional.py`<br>`mypy 07_optional.py` |
| 08 | `08_optional_fix.py` | 15 · X | None: the value might be missing | `python 08_optional_fix.py`<br>`mypy 08_optional_fix.py` |
| 09 | `09_literal.py` | 16 · Literal and Final: fewer valid values | `python 09_literal.py`<br>`mypy 09_literal.py` |
| 10 | `10_callable.py` | 17 · Functions as values: Callable | `python 10_callable.py`<br>`mypy 10_callable.py` |
| 11 | `11_any_object.py` | 18 · Any turns checking off; object doesn't | `python 11_any_object.py`<br>`mypy 11_any_object.py` |
| 12 | `12_quiz_hints.py` | 19 · Quiz: type hints | `mypy 12_quiz_hints.py` |
| 13 | `13_generic_fn.py` | 21 · Generic functions keep the type flowing | `python 13_generic_fn.py`<br>`mypy 13_generic_fn.py` |
| 14 | `14_generic_old.py` | 21 · Generic functions keep the type flowing | `mypy 14_generic_old.py` |
| 15 | `15_generic_cls.py` | 22 · A generic class: Batch[T] | `python 15_generic_cls.py`<br>`mypy 15_generic_cls.py` |
| 16 | `16_protocol.py` | 24 · Protocol: duck typing, checked | `python 16_protocol.py`<br>`mypy --strict 16_protocol.py` |
| 17 | `17_protocol_bad.py` | 25 · When the duck quacks wrong | `python 17_protocol_bad.py`<br>`mypy 17_protocol_bad.py` |
| 18 | `18_runtime_checkable.py` | 25 · When the duck quacks wrong | `python 18_runtime_checkable.py` |
| 19 | `19_typeddict.py` | 26 · TypedDict: types for JSON-shaped dicts | `python 19_typeddict.py`<br>`mypy 19_typeddict.py` |
| 20 | `20_quiz_generics.py` | 27 · Quiz: generics and Protocols | `python 20_quiz_generics.py` |
| 21 | `21_mypy_run.py` | 29 · Install and run mypy | `python 21_mypy_run.py`<br>`mypy 21_mypy_run.py` |
| 22 | `22_narrowing.py` | 31 · Narrowing: checks that change the type | `mypy 22_narrowing.py` |
| 23 | `23_strict.py` | 32 · --strict: no unchecked corners | `mypy 23_strict.py` |
| 24 | `24_strict_on.py` | 32 · --strict: no unchecked corners | `mypy --strict 24_strict_on.py` |
| 25 | `25_escape.py` | 33 · Escape hatches, used honestly | `mypy --strict 25_escape.py` |
| 26 | `26_boiler.py` | 35 · The same class, twice | `python 26_boiler.py`<br>`mypy --strict 26_boiler.py` |
| 27 | `27_dataclass.py` | 35 · The same class, twice | `python 27_dataclass.py`<br>`mypy --strict 27_dataclass.py` |
| 28 | `28_dc_default.py` | 37 · Defaults, and the shared-list trap | `python 28_dc_default.py`<br>`mypy --strict 28_dc_default.py` |
| 29 | `29_dc_default_bad.py` | 37, 43 · Defaults, and the shared-list trap | `python 29_dc_default_bad.py` |
| 30 | `30_dc_order_bad.py` | 37 · Defaults, and the shared-list trap | `python 30_dc_order_bad.py` |
| 31 | `31_frozen.py` | 38 · frozen=True: values you can share | `python 31_frozen.py`<br>`mypy 31_frozen.py` |
| 32 | `32_post_init.py` | 39 · __post_init__: check, then compute | `python 32_post_init.py`<br>`mypy --strict 32_post_init.py` |
| 33 | `33_dc_options.py` | 40 · Three more switches: order, slots, kw_only |  |
| 34 | `34_dc_options_a.py` | 40 · Three more switches: order, slots, kw_only | `python 34_dc_options_a.py` |
| 35 | `35_dc_options_b.py` | 40 · Three more switches: order, slots, kw_only | `python 35_dc_options_b.py` |
| 36 | `36_dc_tools.py` | 41 · asdict, astuple, fields | `python 36_dc_tools.py`<br>`mypy --strict 36_dc_tools.py` |
| 37 | `37_dc_no_check.py` | 42 · The catch: dataclasses trust their input | `python 37_dc_no_check.py`<br>`mypy 37_dc_no_check.py` |
| 38 | `38_quiz_dc.py` | 43 · Quiz: dataclasses | `python 38_quiz_dc.py` |
| 39 | `39_pyd_first.py` | 46 · A first Pydantic model | `python 39_pyd_first.py`<br>`mypy --strict 39_pyd_first.py` |
| 40 | `40_pyd_errors.py` | 47 · Reading a ValidationError | `python 40_pyd_errors.py`<br>`mypy --strict 40_pyd_errors.py` |
| 41 | `41_story_fix.py` | 48 · The 3 a.m. bug, fixed | `python 41_story_fix.py`<br>`mypy 41_story_fix.py` |
| 42 | `42_pyd_fields.py` | 49 · Constraints: Field and Annotated | `python 42_pyd_fields.py`<br>`mypy --strict 42_pyd_fields.py` |
| 43 | `43_pyd_field_validator.py` | 50 · Validators: rules you write | `python 43_pyd_field_validator.py`<br>`mypy --strict 43_pyd_field_validator.py` |
| 44 | `44_pyd_model_validator.py` | 50 · Validators: rules you write | `python 44_pyd_model_validator.py`<br>`mypy --strict 44_pyd_model_validator.py` |
| 45 | `45_pyd_config.py` | 51 · model_config: strict, closed, frozen |  |
| 46 | `46_pyd_config_a.py` | 51 · model_config: strict, closed, frozen | `python 46_pyd_config_a.py` |
| 47 | `47_pyd_config_b.py` | 51 · model_config: strict, closed, frozen | `python 47_pyd_config_b.py` |
| 48 | `48_pyd_config_c.py` | 51 · model_config: strict, closed, frozen | `python 48_pyd_config_c.py` |
| 49 | `49_pyd_serial.py` | 52 · Into and out of JSON | `python 49_pyd_serial.py`<br>`mypy --strict 49_pyd_serial.py` |
| 50 | `50_pyd_nested.py` | 53 · Nested models, precise error paths | `python 50_pyd_nested.py`<br>`mypy --strict 50_pyd_nested.py` |
| 51 | `51_pyd_llm.py` | 54 · Validating a language model's reply | `python 51_pyd_llm.py`<br>`mypy --strict 51_pyd_llm.py` |
| 52 | `52_pyd_schema.py` | 55 · The same model becomes a JSON Schema | `python 52_pyd_schema.py`<br>`mypy --strict 52_pyd_schema.py` |
| 53 | `53_quiz_pyd.py` | 57 · Quiz: Pydantic | `python 53_quiz_pyd.py` |
| 54 | `54_bug_hunt.py` | 59 · Bug hunt: four bugs, one file | `python 54_bug_hunt.py`<br>`mypy 54_bug_hunt.py` |
| 55 | `55_bug_hunt_fixed.py` | 59 · Bug hunt: four bugs, one file | `python 55_bug_hunt_fixed.py`<br>`mypy --strict 55_bug_hunt_fixed.py` |

## 01 · Advanced Python

Slides 1 · `01_cover.py`

```bash
python 01_cover.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "answer.py", line 8, in <module>
    Answer.model_validate_json(reply)
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 847, in model_validate_json
    return cls.__pydantic_validator__.validate_json(
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
        json_data, strict=strict, extra=extra, context=context, by_alias=by_alias, by_name=by_name
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
pydantic_core._pydantic_core.ValidationError: 1 validation error for Answer
confidence
  Input should be less than or equal to 1 [type=less_than_equal, input_value=1.7, input_type=float]
    For further information visit https://errors.pydantic.dev/2.14/v/less_than_equal
```
</details>

## 02 · Warm-up: five lines from the fundamentals

Slides 3 · `02_warmup.py`

```bash
python 02_warmup.py
```

<details><summary>Output we got</summary>

```text
[1, 1]
None
False
TypeError can only concatenate str (not "int") to str
ValueError invalid literal for int() with base 10: '3.5'
```
</details>

## 03 · A bug that passed every check

Slides 7 · `03_story.py`

```bash
python 03_story.py
mypy 03_story.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "service.py", line 8, in <module>
    print(is_confident(0.93, settings["threshold"]))
          ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "service.py", line 6, in is_confident
    return score >= threshold
           ^^^^^^^^^^^^^^^^^^
TypeError: '>=' not supported between instances of 'float' and 'str'
[mypy] Success: no issues found in 1 source file
```
</details>

## 04 · Hints are notes, not rules

Slides 10 · `04_not_enforced.py`

```bash
python 04_not_enforced.py
mypy 04_not_enforced.py
```

<details><summary>Output we got</summary>

```text
7
34
{'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
[mypy] add.py:5: error: Argument 1 to "add" has incompatible type "str"; expected "int"  [arg-type]
add.py:5: error: Argument 2 to "add" has incompatible type "str"; expected "int"  [arg-type]
Found 2 errors in 1 file (checked 1 source file)
```
</details>

## 05 · Annotating values and functions

Slides 13 · `05_basics.py`

```bash
python 05_basics.py
mypy --strict 05_basics.py
```

<details><summary>Output we got</summary>

```text
[bert-base] ['hello', 'typed', 'world']
[mypy] Success: no issues found in 1 source file
```
</details>

## 06 · Collections say what is inside

Slides 14 · `06_collections.py`

```bash
python 06_collections.py
mypy 06_collections.py
```

<details><summary>Output we got</summary>

```text
[0, 1, 2]
[mypy] shapes.py:11: error: Incompatible types in assignment (expression has type "tuple[int, int, int]", variable has type "tuple[int, int]")  [assignment]
shapes.py:12: error: Incompatible types in assignment (expression has type "str", target has type "int")  [assignment]
Found 2 errors in 1 file (checked 1 source file)
```
</details>

## 07 · X | None: the value might be missing

Slides 15 · `07_optional.py`

```bash
python 07_optional.py
mypy 07_optional.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "labels.py", line 6, in <module>
    print(name.upper())
          ^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'upper'
[mypy] labels.py:6: error: Item "None" of "str | None" has no attribute "upper"  [union-attr]
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 08 · X | None: the value might be missing

Slides 15 · `08_optional_fix.py`

```bash
python 08_optional_fix.py
mypy 08_optional_fix.py
```

<details><summary>Output we got</summary>

```text
unknown label
[mypy] Success: no issues found in 1 source file
```
</details>

## 09 · Literal and Final: fewer valid values

Slides 16 · `09_literal.py`

```bash
python 09_literal.py
mypy 09_literal.py
```

<details><summary>Output we got</summary>

```text
data/train.jsonl
data/training.jsonl
[mypy] splits.py:10: error: Argument 1 to "data_path" has incompatible type "Literal['training']"; expected "Literal['train', 'val', 'test']"  [arg-type]
splits.py:11: error: Cannot assign to final name "MAX_LEN"  [misc]
Found 2 errors in 1 file (checked 1 source file)
```
</details>

## 10 · Functions as values: Callable

Slides 17 · `10_callable.py`

```bash
python 10_callable.py
mypy 10_callable.py
```

<details><summary>Output we got</summary>

```text
hello ai
[mypy] steps.py:14: error: List item 0 has incompatible type "Callable[[Sized], int]"; expected "Callable[[str], str]"  [list-item]
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 11 · Any turns checking off; object doesn't

Slides 18 · `11_any_object.py`

```bash
python 11_any_object.py
mypy 11_any_object.py
```

<details><summary>Output we got</summary>

```text
OK
[mypy] any_object.py:7: error: "object" has no attribute "upper"  [attr-defined]
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 12 · Quiz: type hints

Slides 19 · `12_quiz_hints.py`

```bash
mypy 12_quiz_hints.py
```

<details><summary>Output we got</summary>

```text
[mypy] quiz_hints.py:1: error: List item 2 has incompatible type "str"; expected "int"  [list-item]
quiz_hints.py:3: error: No return value expected  [return-value]
quiz_hints.py:7: error: Unsupported operand types for + ("None" and "int")  [operator]
quiz_hints.py:7: note: Left operand is of type "int | None"
Found 3 errors in 1 file (checked 1 source file)
```
</details>

## 13 · Generic functions keep the type flowing

Slides 21 · `13_generic_fn.py`

```bash
python 13_generic_fn.py
mypy 13_generic_fn.py
```

<details><summary>Output we got</summary>

```text
[['a', 'b'], ['c']]
Runtime type is 'int'
Runtime type is 'str'
Runtime type is 'list'
[mypy] generic_fn.py:10: note: Revealed type is "int"
generic_fn.py:11: note: Revealed type is "str"
generic_fn.py:12: note: Revealed type is "list[list[str]]"
Success: no issues found in 1 source file
```
</details>

## 14 · Generic functions keep the type flowing

Slides 21 · `14_generic_old.py`

```bash
mypy 14_generic_old.py
```

<details><summary>Output we got</summary>

```text
[mypy] Success: no issues found in 1 source file
```
</details>

## 15 · A generic class: Batch[T]

Slides 22 · `15_generic_cls.py`

```bash
python 15_generic_cls.py
mypy 15_generic_cls.py
```

<details><summary>Output we got</summary>

```text
[8, 12]
Runtime type is 'Batch'
[mypy] batch.py:16: note: Revealed type is "batch.Batch[int]"
Success: no issues found in 1 source file
```
</details>

## 16 · Protocol: duck typing, checked

Slides 24 · `16_protocol.py`

```bash
python 16_protocol.py
mypy --strict 16_protocol.py
```

<details><summary>Output we got</summary>

```text
4
2
[mypy] Success: no issues found in 1 source file
```
</details>

## 17 · When the duck quacks wrong

Slides 25 · `17_protocol_bad.py`

```bash
python 17_protocol_bad.py
mypy 17_protocol_bad.py
```

<details><summary>Output we got</summary>

```text
3
[mypy] tokenizers_bad.py:13: error: Argument 1 to "count_tokens" has incompatible type "SplitTokenizer"; expected "Tokenizer"  [arg-type]
tokenizers_bad.py:13: note: Following member(s) of "SplitTokenizer" have conflicts:
tokenizers_bad.py:13: note:     Expected:
tokenizers_bad.py:13: note:         def encode(self, text: str) -> list[int]
tokenizers_bad.py:13: note:     Got:
tokenizers_bad.py:13: note:         def encode(self, text: str) -> list[str]
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 18 · When the duck quacks wrong

Slides 25 · `18_runtime_checkable.py`

```bash
python 18_runtime_checkable.py
```

<details><summary>Output we got</summary>

```text
True
```
</details>

## 19 · TypedDict: types for JSON-shaped dicts

Slides 26 · `19_typeddict.py`

```bash
python 19_typeddict.py
mypy 19_typeddict.py
```

<details><summary>Output we got</summary>

```text
dict 3
[mypy] messages.py:10: error: Missing key "content" for TypedDict "Message"  [typeddict-item]
messages.py:10: error: Extra key "contnet" for TypedDict "Message"  [typeddict-unknown-key]
messages.py:11: error: Incompatible types (expression has type "Literal['bot']", TypedDict item "role" has type "Literal['system', 'user', 'assistant']")  [typeddict-item]
Found 3 errors in 1 file (checked 1 source file)
```
</details>

## 20 · Quiz: generics and Protocols

Slides 27 · `20_quiz_generics.py`

```bash
python 20_quiz_generics.py
```

<details><summary>Output we got</summary>

```text
dict
TypeError: isinstance() argument 2 cannot be a parameterized generic
TypeError: Instance and class checks can only be used with @runtime_checkable protocols
Runtime type is 'float'
```
</details>

## 21 · Install and run mypy

Slides 29 · `21_mypy_run.py`

```bash
python 21_mypy_run.py
mypy 21_mypy_run.py
```

<details><summary>Output we got</summary>

```text
0.6
[mypy] stats.py:3: error: Incompatible return value type (got "None", expected "float")  [return-value]
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 22 · Narrowing: checks that change the type

Slides 31 · `22_narrowing.py`

```bash
mypy 22_narrowing.py
```

<details><summary>Output we got</summary>

```text
[mypy] narrowing.py:4: note: Revealed type is "int | str | None"
narrowing.py:7: note: Revealed type is "int | str"
narrowing.py:10: note: Revealed type is "str"
Success: no issues found in 1 source file
```
</details>

## 23 · --strict: no unchecked corners

Slides 32 · `23_strict.py`

```bash
mypy 23_strict.py
```

<details><summary>Output we got</summary>

```text
[mypy] Success: no issues found in 1 source file
```
</details>

## 24 · --strict: no unchecked corners

Slides 32 · `24_strict_on.py`

```bash
mypy --strict 24_strict_on.py
```

<details><summary>Output we got</summary>

```text
[mypy] loader.py:1: error: Function is missing a type annotation  [no-untyped-def]
loader.py:6: error: Call to untyped function "load" in typed context  [no-untyped-call]
Found 2 errors in 1 file (checked 1 source file)
```
</details>

## 25 · Escape hatches, used honestly

Slides 33 · `25_escape.py`

```bash
mypy --strict 25_escape.py
```

<details><summary>Output we got</summary>

```text
[mypy] escape.py:5: note: Revealed type is "Any"
escape.py:7: note: Revealed type is "float"
Success: no issues found in 1 source file
```
</details>

## 26 · The same class, twice

Slides 35 · `26_boiler.py`

```bash
python 26_boiler.py
mypy --strict 26_boiler.py
```

<details><summary>Output we got</summary>

```text
Document(doc_id='d1', text='Hello') True
[mypy] Success: no issues found in 1 source file
```
</details>

## 27 · The same class, twice

Slides 35 · `27_dataclass.py`

```bash
python 27_dataclass.py
mypy --strict 27_dataclass.py
```

<details><summary>Output we got</summary>

```text
Document(doc_id='d1', text='Hello')
True False
[mypy] Success: no issues found in 1 source file
```
</details>

## 28 · Defaults, and the shared-list trap

Slides 37 · `28_dc_default.py`

```bash
python 28_dc_default.py
mypy --strict 28_dc_default.py
```

<details><summary>Output we got</summary>

```text
Document(doc_id='d1', text='Hello', language='en', tags=['draft'])
Document(doc_id='d2', text='Bonjour', language='fr', tags=[])
[mypy] Success: no issues found in 1 source file
```
</details>

## 29 · Defaults, and the shared-list trap

Slides 37, 43 · `29_dc_default_bad.py`

```bash
python 29_dc_default_bad.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "defaults_bad.py", line 3, in <module>
    @dataclass
     ^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/dataclasses.py", line 1450, in dataclass
    return wrap(cls)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/dataclasses.py", line 1440, in wrap
    return _process_class(cls, init, repr, eq, order, unsafe_hash,
                          frozen, match_args, kw_only, slots,
                          weakref_slot)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/dataclasses.py", line 1066, in _process_class
    cls_fields.append(_get_field(cls, name, type, kw_only))
                      ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/dataclasses.py", line 917, in _get_field
    raise ValueError(f'mutable default {type(f.default)} for field '
                     f'{f.name} is not allowed: use default_factory')
ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory
```
</details>

## 30 · Defaults, and the shared-list trap

Slides 37 · `30_dc_order_bad.py`

```bash
python 30_dc_order_bad.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "order_bad.py", line 3, in <module>
    @dataclass
     ^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/dataclasses.py", line 1450, in dataclass
    return wrap(cls)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/dataclasses.py", line 1440, in wrap
    return _process_class(cls, init, repr, eq, order, unsafe_hash,
                          frozen, match_args, kw_only, slots,
                          weakref_slot)
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/dataclasses.py", line 1136, in _process_class
    _init_fn(all_init_fields,
    ~~~~~~~~^^^^^^^^^^^^^^^^^
             std_init_fields,
             ^^^^^^^^^^^^^^^^
    ...<9 lines>...
… (8 more lines)
```
</details>

## 31 · frozen=True: values you can share

Slides 38 · `31_frozen.py`

```bash
python 31_frozen.py
mypy 31_frozen.py
```

<details><summary>Output we got</summary>

```text
Chunk(doc_id='d1', index=1, text='Typed code')
True False
Traceback (most recent call last):
  File "frozen.py", line 14, in <module>
    c.index = 5
    ^^^^^^^
  File "<string>", line 17, in __setattr__
dataclasses.FrozenInstanceError: cannot assign to field 'index'
[mypy] frozen.py:14: error: Property "index" defined in "Chunk" is read-only  [misc]
Found 1 error in 1 file (checked 1 source file)
```
</details>

## 32 · __post_init__: check, then compute

Slides 39 · `32_post_init.py`

```bash
python 32_post_init.py
mypy --strict 32_post_init.py
```

<details><summary>Output we got</summary>

```text
ChunkConfig(size=200, overlap=50, step=150)
Traceback (most recent call last):
  File "chunk_config.py", line 17, in <module>
    ChunkConfig(100, 100)
    ~~~~~~~~~~~^^^^^^^^^^
  File "<string>", line 5, in __init__
  File "chunk_config.py", line 13, in __post_init__
    raise ValueError(f"overlap must be in [0, {self.size})")
ValueError: overlap must be in [0, 100)
[mypy] Success: no issues found in 1 source file
```
</details>

## 33 · Three more switches: order, slots, kw_only

Slides 40 · `33_dc_options.py`

```bash
```

## 34 · Three more switches: order, slots, kw_only

Slides 40 · `34_dc_options_a.py`

```bash
python 34_dc_options_a.py
```

<details><summary>Output we got</summary>

```text
Run(val_loss=0.37, name='b', epochs=10)
Traceback (most recent call last):
  File "runs.py", line 11, in <module>
    Run(0.5, "c")
    ~~~^^^^^^^^^^
TypeError: Run.__init__() takes 1 positional argument but 3 were given
```
</details>

## 35 · Three more switches: order, slots, kw_only

Slides 40 · `35_dc_options_b.py`

```bash
python 35_dc_options_b.py
```

<details><summary>Output we got</summary>

```text
Run(val_loss=0.37, name='b', epochs=10)
Traceback (most recent call last):
  File "runs.py", line 11, in <module>
    runs[0].lr = 0.1
    ^^^^^^^^^^
AttributeError: 'Run' object has no attribute 'lr' and no __dict__ for setting new attributes
```
</details>

## 36 · asdict, astuple, fields

Slides 41 · `36_dc_tools.py`

```bash
python 36_dc_tools.py
mypy --strict 36_dc_tools.py
```

<details><summary>Output we got</summary>

```text
{'doc_id': 'd1', 'text': 'Hello', 'tags': ['intro']}
('d1', 'Hello', ['intro'])
['doc_id', 'text', 'tags']
{"doc_id": "d1", "text": "Hello", "tags": ["intro"]}
[mypy] Success: no issues found in 1 source file
```
</details>

## 37 · The catch: dataclasses trust their input

Slides 42 · `37_dc_no_check.py`

```bash
python 37_dc_no_check.py
mypy 37_dc_no_check.py
```

<details><summary>Output we got</summary>

```text
Document(doc_id=7, text=None)
Traceback (most recent call last):
  File "no_check.py", line 12, in <module>
    print(len(doc.text))
          ~~~^^^^^^^^^^
TypeError: object of type 'NoneType' has no len()
[mypy] Success: no issues found in 1 source file
```
</details>

## 38 · Quiz: dataclasses

Slides 43 · `38_quiz_dc.py`

```bash
python 38_quiz_dc.py
```

<details><summary>Output we got</summary>

```text
True
P(x='1')
TypeError: cannot use 'P' as a set element (unhashable type: 'P')
FrozenInstanceError: cannot assign to field 'x'
```
</details>

## 39 · A first Pydantic model

Slides 46 · `39_pyd_first.py`

```bash
python 39_pyd_first.py
mypy --strict 39_pyd_first.py
```

<details><summary>Output we got</summary>

```text
doc_id='d1' text='Hi' views=42
int
Traceback (most recent call last):
  File "pyd_first.py", line 12, in <module>
    Document.model_validate({"doc_id": 7, "text": None})
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 792, in model_validate
    return cls.__pydantic_validator__.validate_python(
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
        obj,
        ^^^^
    ...<5 lines>...
        by_name=by_name,
        ^^^^^^^^^^^^^^^^
    )
    ^
… (8 more lines)
```
</details>

## 40 · Reading a ValidationError

Slides 47 · `40_pyd_errors.py`

```bash
python 40_pyd_errors.py
mypy --strict 40_pyd_errors.py
```

<details><summary>Output we got</summary>

```text
2 errors
('text',) missing | Field required
('views',) int_parsing | Input should be a valid integer, unable to parse string as an integer
[mypy] Success: no issues found in 1 source file
```
</details>

## 41 · The 3 a.m. bug, fixed

Slides 48 · `41_story_fix.py`

```bash
python 41_story_fix.py
mypy 41_story_fix.py
```

<details><summary>Output we got</summary>

```text
0.8 float
Traceback (most recent call last):
  File "service_fixed.py", line 9, in <module>
    Settings.model_validate_json('{"threshold": "high"}')
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 847, in model_validate_json
    return cls.__pydantic_validator__.validate_json(
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
        json_data, strict=strict, extra=extra, context=context, by_alias=by_alias, by_name=by_name
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
pydantic_core._pydantic_core.ValidationError: 1 validation error for Settings
threshold
  Input should be a valid number, unable to parse string as a number [type=float_parsing, input_value='high', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/float_parsing
[mypy] Success: no issues found in 1 source file
```
</details>

## 42 · Constraints: Field and Annotated

Slides 49 · `42_pyd_fields.py`

```bash
python 42_pyd_fields.py
mypy --strict 42_pyd_fields.py
```

<details><summary>Output we got</summary>

```text
size=512 overlap=64 model='bert-base'
Traceback (most recent call last):
  File "pyd_fields.py", line 12, in <module>
    ChunkConfig(size=0, model="BERT Base")
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 2 validation errors for ChunkConfig
size
  Input should be greater than 0 [type=greater_than, input_value=0, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/greater_than
model
  String should match pattern '^[a-z0-9-]+$' [type=string_pattern_mismatch, input_value='BERT Base', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/string_pattern_mismatch
[mypy] Success: no issues found in 1 source file
```
</details>

## 43 · Validators: rules you write

Slides 50 · `43_pyd_field_validator.py`

```bash
python 43_pyd_field_validator.py
mypy --strict 43_pyd_field_validator.py
```

<details><summary>Output we got</summary>

```text
title='Typed Python'
Traceback (most recent call last):
  File "pyd_field_validator.py", line 15, in <module>
    Document(title="   ")
    ~~~~~~~~^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for Document
title
  Value error, title is empty [type=value_error, input_value='   ', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/value_error
[mypy] Success: no issues found in 1 source file
```
</details>

## 44 · Validators: rules you write

Slides 50 · `44_pyd_model_validator.py`

```bash
python 44_pyd_model_validator.py
mypy --strict 44_pyd_model_validator.py
```

<details><summary>Output we got</summary>

```text
size=200 overlap=50
Traceback (most recent call last):
  File "pyd_model_validator.py", line 15, in <module>
    ChunkConfig(size=100, overlap=100)
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for ChunkConfig
  Value error, overlap must be smaller than size [type=value_error, input_value={'size': 100, 'overlap': 100}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/value_error
[mypy] Success: no issues found in 1 source file
```
</details>

## 45 · model_config: strict, closed, frozen

Slides 51 · `45_pyd_config.py`

```bash
```

## 46 · model_config: strict, closed, frozen

Slides 51 · `46_pyd_config_a.py`

```bash
python 46_pyd_config_a.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "message.py", line 10, in <module>
    Message(role="user", content="Hi", tokens="3")
    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for Message
tokens
  Input should be a valid integer [type=int_type, input_value='3', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/int_type
```
</details>

## 47 · model_config: strict, closed, frozen

Slides 51 · `47_pyd_config_b.py`

```bash
python 47_pyd_config_b.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "message.py", line 10, in <module>
    Message(role="user", content="Hi", tokens=3, temprature=1)
    ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for Message
temprature
  Extra inputs are not permitted [type=extra_forbidden, input_value=1, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/extra_forbidden
```
</details>

## 48 · model_config: strict, closed, frozen

Slides 51 · `48_pyd_config_c.py`

```bash
python 48_pyd_config_c.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "message.py", line 10, in <module>
    m.tokens = 4
    ^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 1116, in __setattr__
    elif (setattr_handler := self._setattr_handler(name, value)) is not None:
                             ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 1152, in _setattr_handler
    _check_frozen(cls, name, value)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 104, in _check_frozen
    raise ValidationError.from_exception_data(
        model_cls.__name__, [{'type': error_type, 'loc': (name,), 'input': value}]
    )
pydantic_core._pydantic_core.ValidationError: 1 validation error for Message
tokens
  Instance is frozen [type=frozen_instance, input_value=4, input_type=int]
    For further information visit https://errors.pydantic.dev/2.14/v/frozen_instance
```
</details>

## 49 · Into and out of JSON

Slides 52 · `49_pyd_serial.py`

```bash
python 49_pyd_serial.py
mypy --strict 49_pyd_serial.py
```

<details><summary>Output we got</summary>

```text
{'doc_id': 'd1', 'created': datetime.datetime(2026, 12, 7, 9, 0), 'tags': []}
{"doc_id":"d1","created":"2026-12-07T09:00:00","tags":[]}
True
[mypy] Success: no issues found in 1 source file
```
</details>

## 50 · Nested models, precise error paths

Slides 53 · `50_pyd_nested.py`

```bash
python 50_pyd_nested.py
mypy --strict 50_pyd_nested.py
```

<details><summary>Output we got</summary>

```text
Traceback (most recent call last):
  File "pyd_nested.py", line 12, in <module>
    Document.model_validate({"doc_id": "d1", "chunks": [
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        {"index": 0, "start": 0, "end": 120},
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        {"index": 1, "start": 100, "end": "the end"},
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ]})
    ^^^
  File "~/.venv/lib/python3.14/site-packages/pydantic/main.py", line 792, in model_validate
    return cls.__pydantic_validator__.validate_python(
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
        obj,
        ^^^^
    ...<5 lines>...
… (9 more lines)
```
</details>

## 51 · Validating a language model's reply

Slides 54 · `51_pyd_llm.py`

```bash
python 51_pyd_llm.py
mypy --strict 51_pyd_llm.py
```

<details><summary>Output we got</summary>

```text
ok    label='positive' confidence=0.92
retry literal_error
retry less_than_equal
retry json_invalid
[mypy] Success: no issues found in 1 source file
```
</details>

## 52 · The same model becomes a JSON Schema

Slides 55 · `52_pyd_schema.py`

```bash
python 52_pyd_schema.py
mypy --strict 52_pyd_schema.py
```

<details><summary>Output we got</summary>

```text
['label', 'confidence']
{'enum': ['positive', 'negative', 'neutral'], 'title': 'Label', 'type': 'string'}
{'maximum': 1, 'minimum': 0, 'title': 'Confidence', 'type': 'number'}
[mypy] Success: no issues found in 1 source file
```
</details>

## 53 · Quiz: Pydantic

Slides 57 · `53_quiz_pyd.py`

```bash
python 53_quiz_pyd.py
```

<details><summary>Output we got</summary>

```text
42
string_type
True
views=0 doc_id='d0' public=False size=1
-1
```
</details>

## 54 · Bug hunt: four bugs, one file

Slides 59 · `54_bug_hunt.py`

```bash
python 54_bug_hunt.py
mypy 54_bug_hunt.py
```

<details><summary>Output we got</summary>

```text
size=None overlap=0
Traceback (most recent call last):
  File "chunks.py", line 22, in <module>
    cache = {Chunk("d1", "hi", 0.4): [0.1, 0.7]}
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: cannot use 'Chunk' as a dict key (unhashable type: 'Chunk')
[mypy] chunks.py:9: error: Missing return statement  [return]
chunks.py:17: error: Missing return statement  [return]
Found 2 errors in 1 file (checked 1 source file)
```
</details>

## 55 · Bug hunt: four bugs, one file

Slides 59 · `55_bug_hunt_fixed.py`

```bash
python 55_bug_hunt_fixed.py
mypy --strict 55_bug_hunt_fixed.py
```

<details><summary>Output we got</summary>

```text
size=512 overlap=64
no chunk for d2
['overlapp', '  Extra inputs are not permitted [type=extra_forbidden, input_value=64, input_type=int]']
[mypy] Success: no issues found in 1 source file
```
</details>
