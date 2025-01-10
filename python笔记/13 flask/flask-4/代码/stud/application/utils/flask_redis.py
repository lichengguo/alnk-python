from redis import StrictRedis
def get_redis_connection(option):
    return StrictRedis(host=option['HOST'], port=option['PORT'], db=option['DB'])