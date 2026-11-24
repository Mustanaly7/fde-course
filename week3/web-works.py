# Practice: reading requests and responses

# 1. Pull a URL apart
# https://api.noorfoods.pk/v2/orders?status=pending&city=Lahore&limit=20

# scheme|   host name     |  path  | query parameter                    |

# 2. Change the question

# HTTP/1.1 200 OK
# Date: Tue, 24 Nov 2026 20:09:15 GMT
# Content-Type: application/json; charset=utf-8
# Transfer-Encoding: chunked
# Connection: keep-alive
# X-RateLimit-Cost: 1.0
# X-RateLimit-Limit: 600.0
# X-RateLimit-Remaining: 599.0
# X-RateLimit-Reset: 1795551002
# X-RateLimit-Window: 60

# {"latitude":31.528997,"longitude":74.38995,"generationtime_ms":0.024199485778808594,"utc_offset_seconds":0,"timezone":"GMT","timezone_abbreviation":"GMT","elevation":219.0,"current_units":{"time":"iso8601","interval":"seconds","temperature_2m":"°C","wind_speed_10m":"km/h"},"current":{"time":"2026-11-24T20:00","interval":900,"temperature_2m":15.2,"wind_speed_10m":3.3}}

# 3. Break it on purpose
# latitude = 200
# HTTP/1.1 400 Bad Request
# Date: Tue, 24 Nov 2026 20:10:57 GMT
# Content-Type: application/json; charset=utf-8
# Content-Length: 81
# Connection: keep-alive
# X-RateLimit-Cost: 1.0
# X-RateLimit-Limit: 600.0
# X-RateLimit-Remaining: 599.0
# X-RateLimit-Reset: 1795551062
# X-RateLimit-Window: 60

# {"error":true,"reason":"Latitude must be in range of -90 to 90°. Given: 200.0."}

# /v1/forcast - path that doesn't exist

# HTTP/1.1 404 Not Found
# Date: Tue, 24 Nov 2026 20:12:39 GMT
# Content-Type: application/json; charset=utf-8
# Content-Length: 35
# Connection: keep-alive

# {"reason":"Not Found","error":true}