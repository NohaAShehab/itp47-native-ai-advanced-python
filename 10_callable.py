from collections.abc import Callable
# function (str) --> str
type Step = Callable[[str], str]  # hint that anything from type Step --> callable like function
#
def strip_tags(text: str) -> str:
    return text.replace("<b>", "").replace("</b>", "")
#
def run_steps(text: str, steps: list[Step]) -> str:
    for step in steps:
        text = step(text)
    return text
#
# res=run_steps("Hello ITI   ", [str.strip, str.upper])
# print(res)
print(run_steps("  <b>Hello</b> AI  ", [str.strip, strip_tags, str.lower]))
print(run_steps("hi", [len]))











