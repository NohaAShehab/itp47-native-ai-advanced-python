
#
# try:
#     # print(10/0)
#     print(name)
#
# except Exception as e:
#     print(f"------hello no issues  {e.__cause__}| {e.__context__} | {e.__class__}")


#
# import logging
# import sys
# logging.basicConfig(level=logging.DEBUG, stream=sys.stdout,
#                           format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
#
#
#
# log = logging.getLogger(__name__)
#
# log.debug("debug message")
# log.info("info message")
# log.warning("warning message")
# log.error("error message")
# log.critical("critical message")

def hello():
    try:
        print("hiii")
    except ZeroDivisionError as e:
        print(e)
        return False
    else:
        print("--- valid")
        return True
    finally:
        # finally block execution preceeds the return
        print("---- We are almost done ----")


    print("---- We are almost done ----")

# res = hello()
print(hello())







