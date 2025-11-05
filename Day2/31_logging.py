import logging

# logging.basicConfig(
#     filename='app.log',
#     filemode='a',  # append mode
#     format='%(asctime)s - %(levelname)s - %(message)s',
#     level=logging.DEBUG
# )

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_function_call(func):
    def decorated(*args, **kwargs):
        logging.info(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result=func(*args, **kwargs)
        logging.info(f"{func.__name__} returned {result}")
        return result
    return decorated


@log_function_call
def add(a,b):
    return a+b

s=add(2,3)
print(f"sum is {s}")