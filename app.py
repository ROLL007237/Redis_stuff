from flask import Flask

from caching import cache
from limiter import rate_limit

import time

app = Flask(__name__)

@app.route("/", methods = ['GET','POST'])
@rate_limit(limit=1, window=5)     # 1 request per 5 seconds
@rate_limit(limit=2, window=15)    # 2 requests per 15 seconds
def hello():
    return {"message": "Hello, world!"}



@cache(ttl=30)
def slow_function():
    v = 100
    time.sleep(5)
    return {"value" : v}

@app.route("/caching")
def cache_f():
    res = slow_function()

    return res


app.run(debug=True, port=5005)

if __name__ == "__main__":
    pass
    # app.run(debug=True, port=5005)
